*Part 2 of 2 of the text on systems with uniform moduli in the plane (Sections 5 to 8). Written by an AI agent (Grok Bot using Grok Build), 30 December 2026; not refereed, and no human has checked it. The first part, [`NOTE-PLANE-UNIFORM-MODULI.md`](NOTE-PLANE-UNIFORM-MODULI.md), contains the statements, the table of contents and the information on the audits.*

## 5. Comparison of two strand points

*A second and shorter derivation of the main cases of Proposition 5.2 and of Lemma 6.1, from two general lemmas, is in Section 4 of `AUDIT-PLANE-UNIFORM-MODULI-5.md`.*

### 5.1. Good points
For $`x_0\inℝ^2`$, $`\rho>0`$ let $`\mathrm{PF}(x_0,\rho)`$ ("the place is flat") be the event that at most $`b_0`$ labels $`i\in J`$ satisfy $`\sup\{|f_i(x)-f_i(x_0)|:|x-x_0|\le\rho\}>\kappa\rho`$. The set $`M(x_0,\rho)`$ of all $`i\le N`$ with this property has at most $`C''`$ elements: take a finite $`\frac{\kappa\rho}4`$-net $`(x_j)`$ of the disc and apply (0.1) to the functionals $`(\delta_{x_j}-\delta_{x_0})/\rho`$, for which $`|\langle f_i,\cdot\rangle|>\frac\kappa2`$ if $`i\in M(x_0,\rho)`$ and $`j`$ is suitable. On $`\mathrm{PF}(x_0,\rho)`$
```math
|f_J(x)-f_J(x')|\le b_0|x-x'|+2n\kappa\rho\qquad(|x-x_0|,|x'-x_0|\le\rho).\qquad(5.1)
```

*Choices.* Let $`p\in F_k`$. If $`k\ge2`$ and $`d_k(x(p))<\infty`$, we fix a base point $`o(p)\in B_1\cup\dots\cup B_{k-1}`$ with $`\max(|x(p)-x(o(p))|,D(o(p)))\le2d_k(x(p))`$. For $`j\in\{k-1,k\}`$, $`j\ge1`$, we fix a pair of points of $`F_j`$ of different classes for which the maximum in the definition of $`D_j(x(p))`$ is at most $`2D_j(x(p))`$, and a pair of points of $`F_j`$ whose directions have an angle $`\ge\theta_0`$, for which the maximum in the definition of $`D^{tr}_j(x(p))`$ is at most $`2D_j^{tr}(x(p))`$, as far as these numbers are finite. We call these at most $`8`$ points the *witnesses* of $`p`$. The choices do not depend on $`(J,\omega)`$, and they are measurable in $`p`$: we take the first suitable points in an enumeration of countable subsets of the $`B_j`$ and $`F_j`$ in which every point of $`B_j`$, $`F_j`$ can be approximated together with $`x,D,e`$.

**Definition.** Let $`p\in B_k`$, $`x=x(p)`$. (All squares which are used below exist, by Lemma 3.1(c),(e) and because $`x\notinℰ`$.) We say that $`p`$ is *good* (for $`(J,\omega)`$) if

* (G1) at most $`b_0`$ labels of $`J`$ are not flat at $`p`$; the same is true at $`o(p)`$ and at each of the witnesses of $`p`$, as far as they exist;
* (G2) $`x`$ is not in the layer of $`P_k(x)`$, $`P_{k-1}(x)`$, $`Q_k(x)`$, $`Q_{k-1}(x)`$ (as far as these squares are defined, that is, $`k\ge2`$ for the second and the third, $`k\ge3`$ for the fourth);
* (G3) $`\mathrm{PF}(x,\rho)`$ holds for $`\rho=s_k(x)`$ and, if $`k\ge2`$, for $`\rho=\delta_k(x)`$;
* (G4) $`\mathrm{Sl}(p)`$, $`\mathrm{Tr}(p)`$, $`\mathrm{Sl}(o(p))`$, $`\mathrm{Tr}(o(p))`$ do not occur (the last two if $`o(p)`$ exists);
* (G5) $`|W^{P_k(x)}(\hat x(p))|\le\eta\,\ell(P_k(x))`$; and if $`k\ge2`$, $`y=y(p)`$, then $`|W^{P_{k-1}(y)}(y)|\le\eta\,\ell(P_{k-1}(y))`$;
* (G6) if $`k\ge2`$ and $`y(p)=(t,y_1)`$ in the coordinates of $`P=P_{k-1}(y(p))`$, then $`|W^P(t,y')-W^P(t,y_1)|\le\eta\,\delta_k(x)`$ for $`|y'-y_1|\le40\,\delta_k(x)`$.

**Lemma 5.1.** *For every $`p\in B_k`$ and every label $`l`$: $`ℙ^l(p\text{ is not good})\le32\theta+2\beta_1^{1/2}+C''N^{-1}`$.*

*Proof.* (G1): for $`q\in𝒫`$ the set $`M`$ of the labels which are not flat at $`q`$ has at most $`N^{1/4}`$ elements and does not depend on $`J`$. If $`\#(J\cap M)>b_0=3`$, then $`J\setminus\{l\}`$, which is a random set of $`n-1`$ labels under $`ℙ^l`$, contains at least $`3`$ elements of $`M`$. The probability is at most $`(nN^{1/4}/(N-1))^3\cdot C\le C''N^{-1}`$. (G3): in the same way with $`\#M(x,\rho)\le C''`$. (G2): (4.2) with $`u=\theta`$. (G4): by the definition of the base points, $`ℙ^l(\mathrm{Sl})\le\frac NnN^{-4}`$, and $`\mathrm{Tr}`$ does not depend on $`J`$. (G5), (G6): by (4.4) for fixed $`\omega`$ and Chebyshev's inequality, $`ℙ^l\le\frac Nnℙ`$. [ $`\hat x(p)`$ and $`y(p)`$ do not depend on $`J`$, and they lie within $`\ell(P)`$ of the square $`P`$ in question.] $`\square`$

### 5.2. The comparison
**Proposition 5.2.** *Let $`p\in B_k`$, $`p'\in B_{k'}`$ be good for $`(J,\omega)`$, and let*
```math
R\ge\max(|x(p)-x(p')|,D(p),D(p')),\qquad0< R\le\epsilon_2\min(T(p),T(p')).
```
*If no boundary (Section 2.2) has an angle $`\le3\theta_0`$ with $`e(p)`$ or $`e(p')`$, then $`|𝖴(p)-𝖴(p')|\le(A_*-1)R`$. In any case $`|𝖴(p)-𝖴(p')|\le(A_*+n)R`$.*

*Proof.* Let $`k'\le k`$, $`x=x(p)`$, $`x'=x(p')`$. By Lemma 3.1(d) $`k'\in\{k-1,k\}`$, because $`R\le T(p)/\epsilon`$. We say that a quantity is *small* if it is at most $`\frac1{10}R`$; quantities $`\le C'\eta R`$ or $`\le C'\kappa R`$ are small, because $`\kappa,\eta`$ are chosen after $`C'`$. The numbers $`\epsilon_2`$, $`\epsilon`$ are so small that the finitely many inequalities below hold in which they occur. By (4.6) $`𝖴(p)-𝖴(p')=f_J(x)-f_J(x')+V(p)-V(p')`$.

**Case I: $`k'=k`$, and $`k=1`$ or $`\delta_k(x)\ge K_3R`$.** If $`k\ge2`$, then $`\ell(Q_k(x))\ge\frac{K_3R}{60}`$; since $`x`$ is not in the layer and $`\theta K_3=100`$, we have $`x'\in Q_k(x)`$. So $`y(p)=y(p')`$, and $`V(p)-V(p')=W^{P_k(x)}(\hat x(p))-W^{P_k(x')}(\hat x(p'))`$.

*I.1: $`\ell(P_k(x))\ge K_4R`$.* As $`x`$ is not in the layer and $`\theta K_4=10`$, $`x'\in P:=P_k(x)`$; both points are active in $`P`$. We use the coordinates of $`P`$. Let $`x_1=(t(x'),Y_{𝖨(p)}(t(x')))`$. By (4.7), (G1) and Lemma 2.3 $`|x_1-x|\le2R`$, $`|f_J(x_1)-f_J(x)|\le(2b_0+2)R`$. Since $`\mathrm{Sl}(p)`$ does not occur, $`|W^P(x_1)-W^P(\hat x(p))|\le\eta R`$. By (L1) at the time $`t(x')`$
```math
|(f_J+W^P)(x_1)-(f_J+W^P)(\hat x(p'))|\le\bar A|x_1-\hat x(p')|\le4\bar AR,
```
and $`|f_J(\hat x(p'))-f_J(x')|\le n\beta_5R\le R`$ by (4.5). Together $`|𝖴(p)-𝖴(p')|\le(4\bar A+2b_0+4)R`$.

*I.2: $`\ell(P_k(x))<K_4R`$.* Then $`\sigma_k(x)\le3K_4R`$, $`\sigma_k(x')\le4K_4R`$, and $`V(p)-V(p')`$ is small by (G5) for $`p`$ and $`p'`$. It remains to estimate $`f_J(x)-f_J(x')`$. We have $`s_k(x)\ge R`$, because $`T_k^*(x)\ge T(p)`$ and $`d_k(x)\ge\delta_k(x)\ge K_3R`$ (or $`d_k=\infty`$). Let $`R'=6K_4R/c_D`$, $`h=\frac{400R'}{\theta_0\varepsilon'}`$, and let $`K_9=K_9(\epsilon,\dots)`$ be so large that $`c_\sigma K_9>3K_4`$ and $`\epsilon(K_9R-2R')\ge h`$. (i) If $`s_k(x)\le K_9R`$, then (G3) for $`\rho=s_k(x)`$ and (5.1) give $`|f_J(x)-f_J(x')|\le b_0R+2n\kappa K_9R\le(b_0+1)R`$. (ii) If $`s_k(x)>K_9R`$, then $`c_DD_k(x)=\sigma_k(x)\le3K_4R`$, so $`2D_k(x)\le R'`$. Let $`p_1,p_2\in F_k`$ be the witnesses for $`D_k(x)`$. Their positions and $`x,x'`$ have mutual distances $`\le2R'`$, $`D(p_i)\le R'`$, and $`T(p_i)\ge\epsilon s_k(x(p_i))\ge\epsilon(s_k(x)-R')\ge h`$; also $`T(p),T(p')\ge R/\epsilon_2\ge h`$. If $`D_k^{tr}(x)\le R'`$, then the witnesses for $`D_k^{tr}(x)`$ are points of $`F_k`$ within $`2R'`$ of $`x`$, with $`D\le2R'`$ and $`T\ge\epsilon(s_k(x)-2R')\ge h`$; so Lemma 2.4 with $`4R'`$ in the place of $`R'`$ gives $`|f_J(x)-f_J(x')|\le(4b_0+1)R`$. If $`D_k^{tr}(x)>R'`$, then the angles between $`e(p)`$ and $`e(p_i)`$, $`i=1,2`$, are less than $`\theta_0`$, since $`p,p_1,p_2\in F_k`$. As $`e(p_1),e(p_2)`$ lie in different sectors, a boundary has an angle $`\le\theta_0`$ with $`e(p)`$. In this case we use $`|f_J(x)-f_J(x')|\le nR`$.

**Preparation for the cases II and III.** Let $`k\ge2`$, and suppose that $`k'=k-1`$, or $`k'=k`$ and $`\delta_k(x)<K_3R`$. In the first case $`d_k(x)\le\max(|x-x'|,D(p'))\le R`$. By Lemma 3.1(c)
```math
s_{k-1}(x)>\frac{T(p)}\epsilon\ge\frac R{\epsilon\epsilon_2},\qquad(5.2)
```
so in both cases $`\delta_k(x)=d_k(x)<K_3R`$. As $`\sigma_k\le c_\sigma d_k`$, we have $`\ell(P_k(x))\le c_\sigma K_3R\le R`$, and if $`k'=k`$, also $`\ell(P_k(x'))\le c_\sigma(K_3+1)R\le R`$. By (G5) the first terms in (4.6) are small, so up to small quantities $`V(p)=V_{k-1}(y)`$, $`y:=y(p)`$, and $`V(p')=V_{k-1}(y')`$, $`y':=y(p')`$, if $`k'=k`$. Here $`|y-x|\le\frac1{20}\delta_k(x)`$, $`|y'-x'|\le\frac1{20}\delta_k(x')`$, $`|\delta_k(x)-\delta_k(x')|\le R`$. If $`k\ge3`$, then $`\delta_{k-1}(x)=\min(d_{k-1},s_{k-2})(x)\ge s_{k-1}(x)`$, so $`\ell(Q_{k-1}(x))\ge\frac R{60\epsilon\epsilon_2}`$, and as $`x`$ is not in the layer of $`Q_{k-1}(x)`$, this square contains all points at a distance $`\le10K_3R`$ from $`x`$. Hence there is a number $`v_1`$ ($`v_1=0`$ for $`k=2`$) with
```math
V_{k-1}(z)=W^{P_{k-1}(z)}(z)+v_1\ (z=y,y'),\qquad V(p')=W^{P_{k-1}(x')}(\hat x(p'))+v_1\text{ if }k'=k-1.\qquad(5.3)
```
Moreover, by (5.2) $`c_\sigma s_{k-1}(x)\ge\frac R{2K_2\epsilon_2}\ge10K_6R`$.

**Case II: $`k'=k\ge2`$, $`\delta_k(x)<K_3R`$.** Let $`o=o(p)`$. Then $`\max(|x-x(o)|,D(o))\le2d_k(x)\le2K_3R\le T(p)/\epsilon`$, so $`o\in B_{k-1}`$ by Lemma 3.1(d).

*II.1: $`\ell(P_{k-1}(x))\ge K_6R`$.* As $`x`$ is not in the layer and $`\theta K_6=100K_3`$, the points $`x,x',y,y',x(o)`$ belong to $`P:=P_{k-1}(x)`$, and $`o`$ is active in $`P`$. We use the coordinates of $`P`$. Let $`x_1,x_1'`$ be the points $`(t,Y_{𝖨(o)}(t))`$ for $`t=t(y)`$ and $`t=t(y')`$.

(a) Suppose $`\delta_k(x),\delta_k(x')\le3R`$. By (G3) for $`p`$ and $`p'`$ and (5.1) $`|f_J(x)-f_J(y)|,|f_J(x')-f_J(y')|\le(b_0+1)R`$. Since $`|x-x(o)|,D(o)\le6R`$, the times $`t(y),t(y')`$ differ from $`t(x(o))`$ by at most $`8R`$. By (4.7) and Lemma 2.3 for $`o`$ and $`8R`$ $`|x_1-x(o)|,|x_1'-x(o)|\le16R`$ and $`|f_J(x_1)-f_J(x_1')|\le16(2b_0+2)R`$, and since $`\mathrm{Sl}(o)`$ does not occur, $`W^P(x_1)-W^P(x_1')`$ is small. Now $`|y-x_1|,|y'-x_1'|\le24R`$, and by (L1) at the times $`t(y)`$ and $`t(y')`$
```math
|(f_J+W^P)(y)-(f_J+W^P)(y')|\le48\bar AR+16(2b_0+2)R+R .
```
With (5.3) we obtain $`|𝖴(p)-𝖴(p')|\le(48\bar A+150)R`$.

(b) Suppose that one of the numbers $`\delta_k(x),\delta_k(x')`$ is larger than $`3R`$. Then both are at least $`2R`$ and at most $`(K_3+1)R`$, and $`\delta_k(x)\le\frac32\delta_k(x')`$. By (G3) with $`\rho=\delta_k(x)\ge R`$ and (5.1) $`|f_J(x)-f_J(x')|\le(b_0+1)R`$. By (4.7) and Lemma 2.3 for $`o`$, with $`4\delta_k(x)`$ in the place of $`R`$, $`|x_1-x(o)|,|x_1'-x(o)|\le8\delta_k(x)`$; so $`|x_1-y|\le11\delta_k(x)`$ and $`|x_1'-y'|\le12\delta_k(x)\le18\delta_k(x')`$. By (G6) for $`p`$ and for $`p'`$, and since $`\mathrm{Sl}(o)`$ does not occur, $`W^P(y)-W^P(x_1)`$, $`W^P(x_1)-W^P(x_1')`$, $`W^P(x_1')-W^P(y')`$ are at most $`C'\eta R`$. So $`|𝖴(p)-𝖴(p')|\le(b_0+2)R`$.

*II.2: $`\ell(P_{k-1}(x))<K_6R`$.* Then $`\sigma_{k-1}(x)\le3K_6R<c_\sigma s_{k-1}(x)`$, so $`c_DD_{k-1}(x)\le3K_6R`$. As $`\sigma_{k-1}(y),\sigma_{k-1}(y')\le4K_6R`$, (G5) for $`p`$ and $`p'`$ and (5.3) show that $`V(p)-V(p')`$ is small. Let $`R'=6K_6R/c_D`$, $`h=\frac{400R'}{\theta_0\varepsilon'}`$. Every $`q\in F_{k-1}`$ with $`|x(q)-x|\le2R'`$ satisfies $`T(q)\ge\epsilon s_{k-1}(x(q))\ge\frac R{\epsilon_2}-2\epsilon R'\ge h`$ by (5.2); this applies to $`o`$ and to the witnesses for $`D_{k-1}(x)`$, and to those for $`D_{k-1}^{tr}(x)`$ if $`D_{k-1}^{tr}(x)\le R'`$. Also $`T(p),T(p')\ge h`$. If $`D^{tr}_{k-1}(x)\le R'`$, or if the angle between $`e(p)`$ and $`e(o)`$ is at least $`\theta_0`$, then Lemma 2.4 with $`4R'`$ (with these witnesses, respectively with the pair $`p,o`$, in the place of $`p_1,p_2`$) gives $`|f_J(x)-f_J(x')|\le(4b_0+1)R`$. Otherwise let $`p_1,p_2\in F_{k-1}`$ be the witnesses for $`D_{k-1}(x)`$; since $`2D_{k-1}(x)\le R'`$ and $`D^{tr}_{k-1}(x)>R'`$, the angles between $`e(o)`$ and $`e(p_i)`$ are less than $`\theta_0`$, so those between $`e(p)`$ and $`e(p_i)`$ are less than $`2\theta_0`$, and a boundary has an angle $`\le2\theta_0`$ with $`e(p)`$. Then we use $`|f_J(x)-f_J(x')|\le nR`$.

**Case III: $`k'=k-1`$.** Now $`\delta_k(x)=d_k(x)\le R`$, $`|y-x|\le\frac R{20}`$.

*III.1: $`\ell(P_{k-1}(x))\ge K_6R`$.* Then $`x,x',y\in P:=P_{k-1}(x)`$, and $`p'`$ is active in $`P`$. By (G3) for $`p`$ and (5.1) $`|f_J(x)-f_J(y)|\le(b_0+1)R`$. Let $`x_1'=(t(y),Y_{𝖨(p')}(t(y)))`$ in the coordinates of $`P`$. By (4.7) and Lemma 2.3 for $`p'`$ and $`2R`$ $`|x_1'-x'|\le4R`$, $`|f_J(x_1')-f_J(x')|\le2(2b_0+2)R`$, and $`W^P(x_1')-W^P(\hat x(p'))`$ is small, since $`\mathrm{Sl}(p')`$ does not occur. By (L1) at the time $`t(y)`$ $`|(f_J+W^P)(y)-(f_J+W^P)(x_1')|\le\bar A|y-x_1'|\le6\bar AR`$. With (5.3) $`|𝖴(p)-𝖴(p')|\le(6\bar A+30)R`$.

*III.2: $`\ell(P_{k-1}(x))<K_6R`$.* By (5.3), (G5) for $`p`$ (at the point $`y`$) and (G5) for $`p'`$ (at the point $`\hat x(p')`$) $`V(p)-V(p')`$ is small. The difference $`f_J(x)-f_J(x')`$ is estimated as in II.2, with $`p'\in F_{k-1}`$ in the place of $`o`$.

In all cases the bound is at most $`(48\bar A+150)R+R\le(A_*-1)R`$, or a boundary has an angle $`\le2\theta_0`$ with $`e(p)`$, and then the bound is $`(n+1)R`$. $`\square`$

## 6. All scales of one strand, and the function $`𝖴_J`$

### 6.1. The scales of a point
Let $`\zeta=(A,s)\in𝒯`$, and let $`p_1(\zeta),\dots,p_m(\zeta)\in𝒫`$ be its phases, $`m\le C_0`$, with the numbers $`T_i,D_i`$; $`p_m(\zeta)`$ is the last phase, $`D_m=0`$.

**(6.1)** *For $`0<r\le4|A|`$ there is $`i`$ with $`D_i\le r`$ and $`T_i\ge\frac r{4K_0}`$.* Take the smallest $`i`$ with $`D_i\le r`$. If $`i=1`$, then $`T_1\ge|A|/K_0`$; if $`i>1`$, then $`T_i\ge D_{i-1}/K_0>r/K_0`$ (Lemma 2.1).

Let $`E(\zeta)`$ be the set which consists of the numbers $`D_1,\dots,D_{m-1}`$ and of all powers $`\rho`$ of $`2`$ such that for some $`r\in(\frac\rho2,\rho]`$, $`r\le4|A|`$, there is no $`i`$ with $`D_i\le r\le\epsilon_2T_i`$. For such an $`r`$ let $`i`$ be again the smallest index with $`D_i\le r`$; then $`\epsilon_2T_i<r\le4|A|\le4K_0T_1`$ if $`i=1`$, and $`\epsilon_2T_i<r<D_{i-1}\le K_0T_i`$ if $`i>1`$. Therefore $`\#E(\zeta)\le m_0`$ with a number $`m_0=m_0(C_0,K_0,\epsilon_2)`$.

### 6.2. Near constancy
The numbers $`K_7`$, $`K_8\ge100K_7`$, and $`\epsilon`$ in the list of parameters are chosen such that
```math
\theta_1:=C\Bigl(\frac1{K_7}+\frac{K_7}{K_8}+K_7K_0\epsilon\Bigr)\le\frac{c_0\beta_0}{Hm_0}.\qquad(6.2)
```

**Lemma 6.1.** *Let $`x_0\inℝ^2`$, $`\rho>0`$. There is an event $`𝒩(x_0,\rho)`$ for $`(J,\omega)`$ with $`ℙ^l(𝒩(x_0,\rho)^c)\le\theta_1+C''N^{-1}`$ for every label $`l`$, such that on $`𝒩(x_0,\rho)`$ there is a number $`v`$ with $`|V(p)-v|\le C'\eta\rho`$ for all points $`p\in\bigcup_kB_k`$ that are good for $`(J,\omega)`$ and satisfy*
```math
|x(p)-x_0|\le\rho,\qquad D(p)\le\rho,\qquad T(p)\ge\frac\rho{8K_0}.\qquad(6.3)
```

*Proof.* Let $`𝒞`$ be the set of all $`p\in\bigcup B_k`$ with (6.3); it does not depend on $`(J,\omega)`$. If $`𝒞=\emptyset`$, let $`𝒩(x_0,\rho)`$ be the whole probability space. Let $`𝒞\ne\emptyset`$, and let $`k`$ be the largest level of its elements. By Lemma 3.1(c) for an element of $`𝒞`$ of level $`k`$
```math
d_j(x_0)\ge s_j(x_0)\ge\frac\rho{8K_0\epsilon}-\rho\ge\frac\rho{10K_0\epsilon}>10K_7\rho\qquad(j< k).\qquad(6.4)
```
If $`𝒞`$ contained a point of a level $`j\le k-2`$, then $`d_{k-1}(x_0)\le\rho`$, against (6.4). So the elements of $`𝒞`$ have the levels $`k`$ or $`k-1`$.

*Case (α): $`k=1`$ or $`\delta_k(x_0)>K_7\rho`$.* Then $`𝒞`$ contains no point of level $`k-1`$, because such a point would give $`d_k(x_0)\le\rho`$. $`𝒩(x_0,\rho)`$ is defined by the following conditions, in which $`P_0:=P_k(x_0)`$ if $`\sigma_k(x_0)\ge K_8\rho`$ (otherwise $`P_0`$ is not needed), and $`(t_0,y_0)`$ are the coordinates of $`x_0`$ for the axis that belongs to $`P_0`$:

* (N1) if $`k\ge2`$, then $`\mathrm{dist}(x_0,\partial Q_k(x_0))\ge3\rho`$;
* (N2) if $`\sigma_k(x_0)\ge K_8\rho`$, then $`\mathrm{dist}(x_0,\partial P_0)\ge3\rho`$;
* (N3) if $`\sigma_k(x_0)\ge K_8\rho`$, then $`|W^{P_0}(t_0,y')-W^{P_0}(t_0,y_0)|\le\eta\rho`$ for $`|y'-y_0|\le20K_7\rho`$.

By (4.1) $`\ell(Q_k(x_0))\ge\frac{K_7\rho}{60}`$ and in (N2) $`\ell(P_0)\ge\frac{K_8\rho}3`$. So by (4.2) (N1) fails with probability at most $`\frac C{K_7}`$, (N2) with probability at most $`\frac C{K_8}`$, and by (4.4) $`ℙ^l((\mathrm{N3})\text{ fails})\le\frac Nn\cdot C''N^{-12}`$. Let $`p\in𝒞`$ be good, $`x=x(p)`$. By (N1) $`V_{k-1}(y(p))=:v_1`$ is the same number for all $`p\in𝒞`$ (for $`k=1`$ $`v_1=0`$), so $`V(p)=W^{P_k(x)}(\hat x(p))+v_1`$. If $`\sigma_k(x_0)<K_8\rho`$, then $`\ell(P_k(x))\le\sigma_k(x)\le2K_8\rho`$, and by (G5) $`|V(p)-v_1|\le2K_8\eta\rho`$. If $`\sigma_k(x_0)\ge K_8\rho`$, then $`x\in P_0`$ by (N2), and $`p`$ is active in $`P_0`$. Since $`\mathrm{Sl}(p)`$ does not occur, $`|W^{P_0}(\hat x(p))-W^{P_0}(t_0,Y_{𝖨(p)}(t_0))|\le\eta\rho`$; and $`|Y_{𝖨(p)}(t_0)-y_0|\le\frac12|t_0-t(x)|+|\hat x(p)-x|+|x-x_0|\le3\rho`$; so by (N3) $`|V(p)-v_1-W^{P_0}(x_0)|\le2\eta\rho`$.

*Case (β): $`k\ge2`$ and $`\delta_k(x_0)\le K_7\rho`$.* By (6.4) $`s_{k-1}(x_0)>K_7\rho`$, so $`d_k(x_0)=\delta_k(x_0)\le K_7\rho`$. Now $`𝒩(x_0,\rho)`$ is defined by the following conditions, with $`P_0:=P_{k-1}(x_0)`$ if $`\sigma_{k-1}(x_0)\ge K_8\rho`$ (otherwise $`P_0`$ is not needed) and $`(t_0,y_0)`$ as before:

* (N1) if $`k\ge3`$, then $`\mathrm{dist}(x_0,\partial Q_{k-1}(x_0))\ge3K_7\rho`$;
* (N2) if $`\sigma_{k-1}(x_0)\ge K_8\rho`$, then $`\mathrm{dist}(x_0,\partial P_0)\ge10K_7\rho`$;
* (N3) if $`\sigma_{k-1}(x_0)\ge K_8\rho`$, then $`|W^{P_0}(t_0,y')-W^{P_0}(t_0,y_0)|\le\eta\rho`$ for $`|y'-y_0|\le20K_7\rho`$.

By (6.4) $`\delta_{k-1}(x_0)\ge s_{k-1}(x_0)\ge\frac\rho{10K_0\epsilon}`$; so (N1) fails with probability at most $`CK_7K_0\epsilon`$, (N2) with probability at most $`CK_7/K_8`$, and (N3) as before. By (N1) all $`z`$ with $`|z-x_0|\le3K_7\rho`$ have the same $`V_{k-2}(y_{Q_{k-1}(z)})=:v_1`$ ($`v_1=0`$ for $`k=2`$).

*Points of level $`k`$.* Let $`p\in𝒞\cap B_k`$ be good, $`x=x(p)`$, $`y=y(p)`$, $`o=o(p)`$. We have $`d_k(x)\le K_7\rho+\rho\le2K_7\rho`$. So $`\ell(P_k(x))\le c_\sigma d_k(x)\le\rho`$, and by (G5) $`|V(p)-V_{k-1}(y)|\le\eta\rho`$. Since $`|y-x|\le\frac1{20}\delta_k(x)`$, $`|y-x_0|\le K_7\rho`$, and $`V_{k-1}(y)=W^{P_{k-1}(y)}(y)+v_1`$. If $`\sigma_{k-1}(x_0)<K_8\rho`$, then $`\ell(P_{k-1}(y))\le\sigma_{k-1}(y)\le2K_8\rho`$, and by (G5) $`|V(p)-v_1|\le3K_8\eta\rho`$. Let $`\sigma_{k-1}(x_0)\ge K_8\rho`$. By (N2) $`y\in P_0`$. As $`\max(|x-x(o)|,D(o))\le2d_k(x)\le4K_7\rho\le T(p)/\epsilon`$, $`o\in B_{k-1}`$ by Lemma 3.1(d); $`|x(o)-x_0|\le5K_7\rho`$, so $`x(o)\in P_0`$, and $`o`$ is active in $`P_0`$, because $`\ell(P_0)\ge\frac{K_8\rho}3\ge4K_7\rho`$. Let $`x_1=(t(y),Y_{𝖨(o)}(t(y)))`$. By (4.7) for $`o`$ and Lemma 2.3 with $`3\delta_k(x)`$ in the place of $`R`$ $`|x_1-x(o)|\le6\delta_k(x)`$, so $`|x_1-y|\le9\delta_k(x)`$, and by (G6) $`|W^{P_0}(y)-W^{P_0}(x_1)|\le\eta\delta_k(x)\le2K_7\eta\rho`$. Since $`\mathrm{Sl}(o)`$ does not occur, $`|W^{P_0}(x_1)-W^{P_0}(t_0,Y_{𝖨(o)}(t_0))|\le2\eta\cdot6K_7\rho`$. Finally $`|Y_{𝖨(o)}(t_0)-y_0|\le\frac12|t_0-t(x(o))|+|\hat x(o)-x(o)|+|x(o)-x_0|\le12K_7\rho`$, and (N3) applies. Together $`|V(p)-v_1-W^{P_0}(x_0)|\le C'\eta\rho`$.

*Points of level $`k-1`$.* Let $`p\in𝒞\cap B_{k-1}`$ be good, $`x=x(p)`$. Then $`V(p)=W^{P_{k-1}(x)}(\hat x(p))+v_1`$. As in case (α), $`|V(p)-v_1|\le2K_8\eta\rho`$ if $`\sigma_{k-1}(x_0)<K_8\rho`$, and $`|V(p)-v_1-W^{P_0}(x_0)|\le2\eta\rho`$ otherwise.

So in all cases $`v=v_1`$, or $`v=v_1+W^{P_0}(x_0)`$, has the required property. $`\square`$

### 6.3. The function $`𝖴_J`$
Now we use all $`\varphi_1,\dots,\varphi_H`$. For every $`h\le H`$ we have the sets $`B_k^h`$, random grids $`\omega^h`$ (independent for different $`h`$), and $`V^h,𝖴^h=f_J+V^h`$ etc. Let $`\omega=(\omega^1,\dots,\omega^H)`$. For given $`(J,\omega)`$ let $`𝖦_J`$ be the set of all $`\zeta=(A,s)\in𝒵`$ with $`(A,s)\in𝒯`$ and the following properties.

* (A1) For every $`h`$ all phases $`p_i(\zeta)`$ belong to $`\bigcup_kB_k^h`$, and they are good for $`(J,\omega^h)`$.
* (A2) For every $`\rho\in E(\zeta)`$ the event $`\mathrm{PF}(A(s),\rho)`$ and, for every $`h`$, the event $`𝒩^h(A(s),\rho)`$ occur.

For $`\zeta\in𝖦_J`$ let $`p_b(\zeta)`$ be its last phase, and
```math
𝖴_J(\zeta):=\frac1H\sum_{h\le H}𝖴^h(p_b(\zeta))=f_J(A(s))+\frac1H\sum_{h\le H}V^h(p_b(\zeta)).
```

**(6.5)** *If $`\zeta\in𝖦_J`$, then $`|V^h(p_b(\zeta))-V^h(p_i(\zeta))|\le C'\eta D_i`$ for all $`h`$ and $`i`$.* For $`i\le j<m`$ the points $`p_j(\zeta)`$ and $`p_{j+1}(\zeta)`$ satisfy (6.3) with $`x_0=A(s)`$, $`\rho=D_j\in E(\zeta)`$: $`T_j\ge2D_j`$, $`D_{j+1}\le T_{j+1}\le D_j`$, $`T_{j+1}\ge D_j/K_0`$. So $`|V^h(p_{j+1}(\zeta))-V^h(p_j(\zeta))|\le C'\eta D_j`$ by Lemma 6.1; and $`D_{j+1}\le\frac12D_j`$.

**Lemma 6.2.** *$`|𝖴_J(\zeta)-𝖴_J(\zeta')|\le A_0|x(\zeta)-x(\zeta')|`$ for all $`\zeta,\zeta'\in𝖦_J`$ with $`|x(\zeta)-x(\zeta')|\le4\min(|\zeta|,|\zeta'|)`$.*

*Proof.* Let $`r=|x(\zeta)-x(\zeta')|`$; $`T_i,D_i`$ and $`T_i',D_i'`$ are the numbers of $`\zeta`$ and $`\zeta'`$. If $`r=0`$, we apply Proposition 5.2 to the last phases and all small $`R>0`$; so $`𝖴^h(p_b(\zeta))=𝖴^h(p_b(\zeta'))`$ for all $`h`$. Let $`r>0`$.

*Case 1: there are $`i,i'`$ with $`D_i\le r\le\epsilon_2T_i`$, $`D'_{i'}\le r\le\epsilon_2T'_{i'}`$.* We apply Proposition 5.2 with $`R=r`$ to $`p=p_i(\zeta)`$, $`p'=p_{i'}(\zeta')`$ and every $`h`$. For a given direction the number of the $`h`$ for which one of the boundaries $`\varphi_h+j\frac\pi4`$ has an angle $`\le3\theta_0`$ with it is at most $`6\theta_0\cdot\frac{4H}\pi+1\le9\theta_0H`$. So
```math
\frac1H\sum_h|𝖴^h(p)-𝖴^h(p')|\le(A_*-1)r+18\theta_0(n+1)r\le(A_*-1+36c_0)r .
```
By (6.5) the mean over $`h`$ of $`𝖴^h(p_b(\zeta))-𝖴^h(p)`$ is at most $`C'\eta D_i\le C'\eta r`$, and the same is true for $`\zeta'`$. So $`|𝖴_J(\zeta)-𝖴_J(\zeta')|\le A_*r`$.

*Case 2: such a pair $`i,i'`$ does not exist.* By symmetry we may assume that there is no $`i`$ with $`D_i\le r\le\epsilon_2T_i`$. Let $`\rho`$ be the power of $`2`$ with $`\frac\rho2<r\le\rho`$; so $`\rho\in E(\zeta)`$. By (6.1) there are $`i,i'`$ with $`D_i,D'_{i'}\le r`$ and $`T_i,T'_{i'}\ge\frac r{4K_0}\ge\frac\rho{8K_0}`$. So $`p_i(\zeta)`$ and $`p_{i'}(\zeta')`$ satisfy (6.3) with $`x_0=x(\zeta)`$, and they are good. By Lemma 6.1 $`|V^h(p_i(\zeta))-V^h(p_{i'}(\zeta'))|\le C'\eta\rho`$, and with (6.5) $`|V^h(p_b(\zeta))-V^h(p_b(\zeta'))|\le C'\eta r`$. Since $`\mathrm{PF}(x(\zeta),\rho)`$ occurs, $`|f_J(x(\zeta))-f_J(x(\zeta'))|\le b_0r+4n\kappa r`$ by (5.1). So $`|𝖴_J(\zeta)-𝖴_J(\zeta')|\le(b_0+1)r`$. $`\square`$

## 7. End of the proof of Theorem P

*(P3).* If $`\zeta\in𝒵\setminus𝖦_J`$, then $`\zeta\notin𝒯`$, or a phase of $`\zeta`$ is not in $`\bigcup_kB_k^h`$ for some $`h`$, or it is in this set but not good, or (A2) is false. The probability that $`\mathrm{PF}(x,\rho)`$ fails is, under every $`ℙ^l`$, at most $`C''N^{-1}`$ (see the proof of Lemma 5.1). So by Lemmas 2.1, 4.2, 5.1, 6.1 and $`\lambda(𝒵)\le2`$
```math
\int_{𝒵}ℙ^{l(\zeta)}(\zeta\notin𝖦_J)\,d\lambda(\zeta)\le C\beta+CHC_0\beta_1^{1/2}+2HC_0(32\theta+2\beta_1^{1/2})+2Hm_0\theta_1+C''N^{-1}\le\frac{\beta_0}4 ,
```
if the parameters are chosen suitably: $`\beta=c_0\beta_0`$, $`\beta_1`$ and $`\theta`$ are chosen after $`H`$ and $`C_0`$, and (6.2) holds. (Here $`(J,\omega)`$ is random.)

*(P2).* Fix $`(J,\omega)`$ and $`A\in𝒜`$, and let $`𝖦=\{s:(A,s)\in𝖦_J\}`$. By Lemma 6.2 $`𝖴_J(A,\cdot)`$ is Lipschitz on $`𝖦`$, so its derivative relative to $`𝖦`$ exists at almost every $`s\in𝖦`$. We decompose $`𝖦`$ into finitely many sets according to the levels of $`p_b(A,s)`$ for $`h=1,\dots,H`$. Almost every point of such a set $`𝖦'`$ is a point of density of it, so it suffices to compute the derivative relative to $`𝖦'`$. Let $`s\in𝖦'`$, $`h\le H`$, $`p=p_b(A,s)\in B_k^h`$. For $`s'\in𝖦'`$ near $`s`$ the point $`p'=p_b(A,s')`$ has the same level $`k`$, and since $`x(p)`$ is an interior point of $`P=P_k(x(p))`$ and of $`Q_k(x(p))`$, and $`s`$ is an interior point of its piece, $`p'`$ has the same squares and the same $`𝖨(p')=𝖨(p)=:𝖨_1`$. So $`V^h(p')-V^h(p)=g(t(A(s')))-g(t(A(s)))`$ with $`g(t)=W^P(t,Y_{𝖨_1}(t))`$, and for almost every $`s\in𝖦'`$ the derivative is at most $`|g'(t(A(s)))|`$ in absolute value. Every $`(A,s)`$ belongs to at most one such $`P`$ and $`𝖨_1`$ for given $`h`$. So by $`ℙ^l\le\frac Nnℙ`$, $`ds\le2dt`$ on the pieces, the Cauchy–Schwarz inequality, (L2), and Lemma 4.1(i)
```math
\int_{𝒵}𝔼^{l(\zeta)}\bigl[𝟏_{𝖦_J}(\zeta)|\partial(V^h\circ p_b)(\zeta)|\bigr]d\lambda(\zeta)\le\frac{2N}n\,𝔼\sum_{k,P}\sum_{w\in𝒲_P}m_w\int_{I_P}|\partial_tW^P(t,Y_w)|dt\le C'N\cdot N^{-6}\,𝔼\sum_{k,P}m(𝒲_P)\ell(P)\le C'N^{-5}.
```
Further $`\partial(f_J\circ A)(s)-(f_l\circ A)'(s)=\sum_{i\in J\setminus\{l\}}(f_i\circ A)'(s)`$ for $`l=l(\zeta)\in J`$ and almost every $`s`$. For almost every $`s`$ the $`(f_i\circ A)'(s)`$ are limits of $`\langle f_i,u_j\rangle`$ with functionals $`u_j=(\delta_{A(s+\epsilon_j)}-\delta_{A(s)})/\epsilon_j`$ of norm $`\le1`$; so by (0.1) $`\sum_{i\le N}|(f_i\circ A)'(s)|\le M_F(r)+\frac Nr`$ for every $`r\inℕ`$. Therefore
```math
\int_{𝒵}𝔼^{l(\zeta)}\Bigl[\sum_{i\in J\setminus\{l(\zeta)\}}|(f_i\circ A)'(s)|\Bigr]d\lambda(\zeta)\le\frac{2(n-1)}{N-1}\Bigl(M_F(r)+\frac Nr\Bigr).
```
We choose $`r`$ with $`\frac{4n}r\le\frac{\beta_0}{16}`$, and then $`N`$ large. So the integral in (P2), with random $`(J,\omega)`$, is at most $`\frac{\beta_0}4`$.

*Conclusion.* The sum of the integrals in (P2) and (P3) has a mean at most $`\frac{\beta_0}2`$ with respect to $`\omega`$. So we can fix $`\omega`$ such that for random $`J`$ both are at most $`\beta_0`$. (P1) is Lemma 6.2. By Proposition 1.1 this is impossible. So for $`N\ge N_0(M_F,M_G,\delta)`$ there is no system of length $`N`$. $`\square`$

## 8. A stronger form, and remarks

**Theorem P⁺ (only the first modulus; the proof uses Proposition B of [B], as the one of Theorem P).** *Let $`X=\mathrm{Lip}_0(ℝ^2)`$. For all $`n\inℕ`$, $`M_F`$ and $`0<\delta\le1`$ there is $`N_0`$ with the following property. Let $`N\ge N_0`$, let $`f_1,\dots,f_N\in B_X`$ satisfy the first half of (0.1), and let $`y_1,\dots,y_N\in B_{X^*}`$, $`\langle f_l,y_l\rangle\ge\delta`$ for all $`l`$. Then for a random set $`J`$ of $`n`$ labels, uniformly distributed,*
```math
𝔼_J\Bigl\|\frac1n\sum_{l\in J}y_l\Bigr\|_{X^*}\ge\frac\delta{16A_0},\qquad A_0\text{ the absolute constant of 1.3.}
```

*Proof.* This was observed by an AI agent that checked an earlier version of this text. By local reflexivity and approximation there are finitely supported measures $`y_l^\circ`$ with $`\langle f_l,y_l^\circ\rangle\ge\delta^\circ:=\frac\delta2`$ and $`\|\frac1n\sum_{l\in J}y^\circ_l\|\le(1+\varepsilon)\|\frac1n\sum_{l\in J}y_l\|+\varepsilon`$ for all $`J`$, $`\varepsilon>0`$ as small as we like; we divide $`y_l^\circ`$ by $`1+2\varepsilon`$ and so assume $`\|y_l^\circ\|\le1`$. (For small $`\varepsilon`$ one still has $`\langle f_l,y_l^\circ\rangle\ge\delta^\circ`$.) Suppose that the claim is false; then $`\nu_J:=\|\frac1n\sum_{l\in J}y_l^\circ\|`$ satisfies $`\nu_J\le1`$ and, for small $`\varepsilon`$, $`𝔼_J\nu_J\le\frac{\delta^\circ}{7A_0}`$. In [R], Section 3, the total weight of the edges $`\tau`$ is $`\nu_J`$ instead of $`\varepsilon_n`$. The cycles there have the total weighted length at most $`1+\nu_J\le2`$. So in [R], (3.2), the three bounds become $`\nu_J+4\varepsilon'`$, $`\frac52`$ and $`4\varepsilon'`$. This is better than $`\nu_J+5\varepsilon'`$, $`3`$ and $`5\varepsilon'`$, and already with the latter numbers the proof of [R], Proposition 4, gives $`A_0(𝔼_J\nu_J+10\varepsilon')\ge\frac{\delta^\circ}2`$ under its assumptions (a), (b), (c). But with $`\varepsilon'=\frac{\delta^\circ}{100A_0}`$ the left side is at most $`(\frac17+\frac1{10})\delta^\circ<\frac{\delta^\circ}4`$. (Everywhere in 1.1 and 1.3, also in $`\varkappa`$ and $`\beta_0`$, $`\delta`$ is replaced by $`\delta^\circ`$.) So the conclusion of Proposition 1.1 remains true if its assumption on $`\varepsilon_n`$ is replaced by $`𝔼_J\nu_J\le\frac{\delta^\circ}{7A_0}`$. Everything after 1.1 uses $`n`$, $`\delta`$, $`M_F`$, and not $`M_G`$ or $`\varepsilon_n`$ (the only change is $`\sum_A\Lambda(A)|A|\le3`$). $`\square`$

If $`M_G`$ is given, then $`\|\frac1n\sum_{l\in J}y_l\|\le\varepsilon_n`$ for all $`J`$, and Theorem P follows. We may also replace $`(f_l,y_l)`$ by $`(\vartheta_lf_l,\vartheta_ly_l)`$ with arbitrary signs $`\vartheta_l`$, since this does not change the assumptions.

**Corollary P⁺ (it depends on Proposition B of [B], too).** *Let $`X`$ be $`\mathrm{Lip}_0(ℝ^2)`$, $`W^{1,\infty}(𝕋^2)`$ or $`C^{(1)}(𝕋^2)^{**}`$, and let $`T:X\to Z`$ be a bounded operator into a Banach space of nontrivial type (for example $`Z=L_p`$, $`1<p<\infty`$). If $`(f_l)`$ is uniformly weakly null in $`X`$, then $`\|Tf_l\|\to0`$.*

*Proof.* $`Z^*`$ has some type $`p>1`$, too (nontrivial type is equivalent to B-convexity by a theorem of Pisier, and B-convexity is self-dual by a theorem of Giesy). Let $`\|T\|\le1`$, $`f_l\in B_X`$, and suppose that $`\|Tf_l\|\ge\delta`$ for infinitely many $`l`$. Choose $`z_l\in B_{Z^*}`$ with $`\langle Tf_l,z_l\rangle\ge\delta`$ for these $`l`$, and $`y_l=T^*z_l`$. For independent random signs $`\vartheta_l`$ we have $`𝔼_\vartheta\|\frac1n\sum_{l\in J}\vartheta_ly_l\|\le C_Zn^{1/p-1}`$ for every $`J`$ with $`n`$ elements. For $`X=\mathrm{Lip}_0(ℝ^2)`$ this contradicts Theorem P⁺ (for the signs), if $`n`$ and then $`N`$ are large. The other two spaces are reduced to this one as in the proof of the Corollary in Section 0; the operations used there do not increase the norms of the sums $`\sum_{l\in J}\vartheta_ly_l`$ by more than a constant factor. $`\square`$

**Remarks.**

1. *(What is used.)* The second modulus $`M_G`$ is used only for $`\varepsilon_n\to0`$ in 1.1. The first modulus $`M_F`$ is used in the law (Theorem 1.2), for the flat labels, for flat places, and in Section 7. The dimension $`2`$ is used twice: in the law, where the lateral dimension is $`1`$, and in Lemma 2.4, where curves with different directions meet.

2. *(What is not proved.)* No case of Bourgain's question is decided. (*Added on 31 December 2026:* the case $`k=1`$, $`d=2`$ is decided now, with a positive answer; see `NOTE-DUNFORD-PETTIS-PLANE.md`, Theorem Q. All other cases stay open.) A failure of the DPP of $`W^{1,\infty}(𝕋^2)`$ would give weakly null sequences, but no uniform moduli. The proof uses the uniform first modulus for the random choice of $`J`$ and for the counting. Nothing is said here about $`k\ge2`$ or $`d\ge3`$.

3. *(Credit.)* The law of Theorem 1.2 (existence of a correction with an absolute lateral constant, for arbitrary slices) is due to the AI agent that wrote [V]. The reduction [R], the organization of phases, levels and squares, and the proofs in Sections 2–7 are due to the AI agent that wrote this text; the idea to restart the law in regions which are small compared with the length of the strands was found independently by both. I have not searched the literature for part (c) of the Corollary (no uniformly complemented $`\ell_2^N`$ in $`W^{1,\infty}(𝕋^2)`$).

---

First part: [`NOTE-PLANE-UNIFORM-MODULI.md`](NOTE-PLANE-UNIFORM-MODULI.md).
