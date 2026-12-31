*Part 2 of 7 of the note on the nonlinear Schrödinger equation with Dirichlet boundary conditions (Sections 3.6 to 3.8). Written by an AI agent (Grok Bot using Grok Build), 30 December 2026; not refereed, and no human has checked it. The first part, [`NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.md`](NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.md), contains the theorem, the conventions, the table of contents and the information on the audits.*

## 3. A normal form without small divisors (continued)

### 3.6 The normal form

For $`i\ge2`$ let $`𝒮_i=\{\lambda\in𝒫:2^i\le𝗊(\lambda)<2^{i+1}\}`$ and $`D_i=\frac12\Gamma4^i=2^94^i`$. These sets are disjoint, their union is $`𝒫`$, and $`|D|\ge D_i`$ on $`𝒮_i`$ by (3.9).

**Lemma 3.8.** *Let $`T`$ be a tree with at least two vertices, such that $`\lambda_w\in𝒮_i`$ for all vertices $`w`$ except possibly the root. Let $`R=R(T)`$, and let $`\lambda=\lambda(T)`$ have a simple pair.*

*(a) $`v_1(\lambda)\ge2^i/R^2`$.*

*(b) $`v_2(\lambda)\ge2^i/(2R^2)`$; or $`i_2=i_2(\lambda)`$ exists and there is a $`y\in\{\langle i_1\rangle,\langle i_2\rangle,||i_1|-|i_2||\}`$, $`i_1=i_1(\lambda)`$, with $`y\le2^i\le2Ry`$.*

*Proof.* Let $`w`$ be a vertex which is not the root, let $`𝔠_1,𝔠_2`$ be the two largest letters of $`\lambda_w`$, and $`𝔠_3`$ a third one with $`\langle𝔠_3\rangle=v(\lambda'_w)`$. As $`2^i\le|\lambda_w|\langle𝔠_3\rangle<2^{i+1}`$, $`2^i/|\lambda_w|\le\langle𝔠_3\rangle<2^{i-1}`$ and $`\langle𝔠_1\rangle,\langle𝔠_2\rangle\ge\Gamma4^i`$. The branches $`T_{𝔠_1},T_{𝔠_2},T_{𝔠_3}`$ are disjoint, and by (3.3) each of them contains a leaf with $`\langle\cdot\rangle\ge2^i/R^2`$. One of these three leaves does not belong to the pair $`i_1`$; this proves (a). If $`i_2`$ does not exist, $`v_2=v_1`$, and (b) follows.

(b) Let $`i_2`$ exist and let $`v_2(\lambda)<y_0:=2^i/(2R^2)`$. As $`v_2\ge1`$, $`y_0>1`$. The leaves $`(i_1,\pm),(i_2,\pm)`$ are called distinguished; all others satisfy $`\langle\cdot\rangle<y_0`$. So each of the three branches contains a distinguished leaf. We have $`\langle𝔠_\nu\rangle\ge2^i/R=2Ry_0>1`$ for $`\nu=1,2,3`$, and by conservation of momentum the mode of $`𝔠_\nu`$ is, up to a sign and an error of at most $`Ry_0\le\frac12\langle𝔠_\nu\rangle`$, equal to the sum $`\sum\pm n`$ over the distinguished leaves in $`T_{𝔠_\nu}`$. If $`T_{𝔠_3}`$ contains only one distinguished leaf, then its mode satisfies $`\frac12\langle𝔠_3\rangle\le\langle\cdot\rangle\le\frac32\langle𝔠_3\rangle`$, and $`y=\langle\cdot\rangle`$ has the asserted property. Otherwise $`T_{𝔠_3}`$ contains two of them, and $`T_{𝔠_1},T_{𝔠_2}`$ one each. The latter ones have modes of absolute value $`\ge\frac12\Gamma4^i>2^{i+1}`$. The two distinguished leaves in $`T_{𝔠_3}`$ are not conjugate, because otherwise their momenta would cancel. So their modes are $`i_1`$ and $`i_2`$, the modes of the other two are also $`i_1`$ and $`i_2`$, and $`|i_1|,|i_2|>2^{i+1}`$. As $`|\pm i_1\pm i_2|\le\frac32\langle𝔠_3\rangle<2^i`$, this number is $`y=||i_1|-|i_2||`$, and $`\frac12\langle𝔠_3\rangle\le y\le\frac32\langle𝔠_3\rangle`$. Again $`y\le2^i\le R\langle𝔠_3\rangle\le2Ry`$. ∎

**Proposition 3.9.** *Let $`p\inℕ`$. There are $`\varepsilon_1>0`$, $`C\ge1`$ and $`c\in(0,1)`$, which depend only on $`p`$, with the following property. Let $`P`$ be a real Hamiltonian, invariant under $`𝖲`$, with (2.5), without simple pairs, with monomials of degree $`\ge4`$, whose coefficients $`\widetilde P(\lambda)`$ do not change if the modes of $`\lambda`$ are renamed injectively such that (2.5) remains true, and let $`\varepsilon:=|P|_\rho\le\varepsilon_1`$ for some $`\rho\in(0,1]`$. Let $`P_{(4)}`$ be the sum of the terms of $`P`$ with $`|\lambda|=4`$, $`k(\lambda)\ne0`$, and $`F_{(1)}=\sum\frac1{\mathrm iD(\lambda)}P_\lambda X^\lambda`$ over the same $`\lambda`$. There are maps $`\Xi_0=\varphi^1_{F_{(1)}}`$ and $`\Xi_1,\dots,\Xi_{6+p}`$, each of which is an infinite composition $`\lim_{L\to\infty}\varphi^1_{F_1}\circ\dots\circ\varphi^1_{F_L}`$ of flows of real Hamiltonians $`F_i`$ which are invariant under $`𝖲`$ and satisfy (2.5), such that $`\Xi=\Xi_0\circ\Xi_1\circ\dots\circ\Xi_{6+p}`$ satisfies $`(𝒩+P)\circ\Xi=𝒩+P'`$ with*

```math
|P'|_{c\rho},\quad|P'|_{W^p,c\rho},\quad|P'|_{V_2,c\rho},\quad\|P'\|_{𝒢,c\rho}\ \le C\varepsilon, \qquad(3.10)
```

*and $`P'`$ has the order $`6`$. $`P'`$ contains no monomials with $`|\lambda|=4`$, $`k(\lambda)\ne0`$. Its monomials with $`|\lambda|=4`$, $`k(\lambda)=0`$ are the same as those of $`P`$, and its monomials with $`|\lambda|=6`$, $`k(\lambda)=0`$ are the same as those of $`P+\frac12\{P_{(4)},F_{(1)}\}`$.*

*Proof.* $`C`$ denotes constants which depend on $`p`$. As $`\{𝒩,X^\lambda\}=-\mathrm iD(\lambda)X^\lambda`$, the function $`F=\sum_{\lambda\in𝒮}\frac{P_\lambda}{\mathrm iD(\lambda)}X^\lambda`$ satisfies $`\{𝒩,F\}=-P_{𝒮}`$, where $`P_{𝒮}`$ is the partial sum of $`P`$ over a set $`𝒮`$ of monomials with $`D\neq0`$, $`𝒮=\bar{𝒮}=𝖲𝒮`$, and

```math
(𝒩+P)\circ\varphi_F^1=𝒩+P-P_{𝒮}+\Delta,\qquad\Delta=\sum_{n\ge1}\frac1{n!}\mathrm{ad}_F^n\bigl(P-\tfrac1{n+1}P_{𝒮}\bigr). \qquad(3.11)
```

In this proof (3.11) is used as a rule for the coefficients. The domains of the maps and the convergence are considered in Lemma 3.10.

*Step 0.* Let $`𝒮=\{|\lambda|=4,k(\lambda)\ne0\}`$ and $`F=F_{(1)}`$. By Lemma 3.2(a) all vertices of $`F`$ are good or bad, $`|D|\ge2`$, and $`\Delta`$ contains only degrees $`\ge4+4-2=6`$. In the later steps only degrees $`\ge4+6-2=8`$ are produced, and only monomials with $`k(\lambda)\ne0`$ are removed. The terms of degree $`6`$ in $`\Delta`$ are $`\frac12\{P_{(4)},F_{(1)}\}+\{P_{4,0},F_{(1)}\}`$, where $`P_{4,0}`$ is the sum of the terms with $`|\lambda|=4`$, $`k(\lambda)=0`$. $`P_{4,0}`$ is a function of the $`|u_n|^2`$; so $`\{P_{4,0},X^\lambda\}`$ is the product of $`X^\lambda`$ with a function of the $`|u_n|^2`$, which vanishes if $`k(\lambda)=0`$, and therefore $`\{P_{4,0},F_{(1)}\}`$ contains only monomials with $`k\ne0`$. This proves the last two sentences of the proposition for the result $`P^0=P-P_{𝒮}+\Delta`$ of Step 0, and for all later ones.

Let $`T`$ be a tree in $`\mathrm{ad}_F^n(\dots)`$. All $`\lambda_v`$ have no simple pairs. By Lemma 3.4, for $`l=1,2`$, $`V_l(\lambda(T))\le8R^4`$, or $`V_l(\lambda(T))\le\langle i_1\rangle\le2w_1(k(\lambda_v))\le16|D(\lambda_v)|`$ for a vertex $`v`$ of $`F`$, or $`V_2(\lambda(T))\le\langle i_1\rangle\le2\langle i_2\rangle\le4w_1(k(\lambda_{v'}))\le32|D(\lambda_{v'})|`$ for a vertex $`v'`$ of $`F`$. So $`V_l(\lambda(T))\le32R^4\prod_v|D(\lambda_v)|`$, and Lemma 3.1 with $`𝔴_0=1`$, $`𝔴_1=|D|`$ and a fixed $`\delta`$ gives $`|\Delta|_{V_l,\rho/e}\le C\varepsilon^2`$; the same holds for $`|\Delta|_{\rho/e}`$. Hence $`|P^0|_{V_2,\rho/e}\le2\varepsilon`$, if $`\varepsilon_1`$ is small.

*The class $`𝒢`$.* Let $`\lambda'`$ and $`𝗊=𝗊(\lambda')`$ be as in Section 3.4, and $`|h|>2𝗊`$. The modes of the letters of $`\mathrm{pair}_h(\lambda')`$ do not occur in $`\lambda'`$. If $`\lambda'`$ is non-diagonal, they are different from each other. If $`\lambda'`$ is diagonal, they form a simple pair, and $`P_{\lambda'}(h)=0`$. So by the assumption on $`P`$ $`P_{\lambda'}(h)`$ does not depend on $`h`$ for $`|h|>2𝗊`$, and remark (i) in Section 3.5 gives $`\|P\|_{𝒢,\rho}\le C\varepsilon`$. The same is true for $`P_{(4)}`$, because for $`|h|>2𝗊`$ $`k(\lambda'\cup\mathrm{pair}_h(\lambda'))\ne0`$ if $`\lambda'`$ is non-diagonal. By Lemma 3.5 $`(F_{(1)})_{\lambda'}(h)=-\mathrm i\,\mathrm{const}\cdot\zeta e(\zeta)`$, $`\zeta=1/h`$, for non-diagonal $`\lambda'`$ and $`|h|>2𝗊^2`$, and it is $`0`$ for diagonal $`\lambda'`$; and $`|\widetilde F_{(1)}|\le\frac12|\widetilde P_{(4)}|`$. As in the proof of Lemma 3.7(b) we get $`\|F_{(1)}\|_{𝒢,\rho}\le C\varepsilon`$. So Lemma 3.6 with a fixed $`\delta`$ shows $`\|P^0\|_{𝒢,\rho/e}\le C\varepsilon`$.

*Step 1: six symbolic sweeps.* A *symbolic sweep* is the following procedure. It starts with a function $`P^{(2)}`$ which has the order $`\mu\le5`$, with $`\|P^{(2)}\|_{𝒢,\rho_2}\le a`$, $`|P^{(2)}|_{V_2,\rho_2}\le a`$. Let $`\delta_i=\frac1{20}i^{-2}`$, $`\rho_{i+1}=e^{-3\delta_i}\rho_i`$, $`i\ge2`$; so $`\rho_i\ge\rho_\infty\ge e^{-1/2}\rho_2`$. If $`P^{(i)}`$ has been defined, let $`F_i=\sum_{\lambda\in𝒮_i}\frac1{\mathrm iD(\lambda)}P^{(i)}_\lambda X^\lambda`$, and let $`P^{(i+1)}=P^{(i)}-P^{(i)}_{𝒮_i}+\Delta_i`$ be the result of (3.11). The result of the sweep is $`P^{(\infty)}=\lim P^{(i)}`$. For all $`i`$

```math
P^{(i)}=P^{(2)}-P^{(2)}_{𝒮_2\cup\dots\cup𝒮_{i-1}}+\sum_{2\le l< i}\bigl(\Delta_l-(\Delta_l)_{𝒮_{l+1}\cup\dots\cup𝒮_{i-1}}\bigr),\qquad|\widetilde P^{(i)}(\lambda)|\le|\widetilde P^{(2)}(\lambda)|+\sum_{l< i}|\widetilde\Delta_l(\lambda)|. \qquad(3.12)
```

*(1) The class $`𝒢`$.* By Lemma 3.7(a) $`\|P^{(i)}\|_{𝒢,\rho_i}\le C_1\bigl(a+\sum_{l<i}\|\Delta_l\|_{𝒢,\rho_{l+1}}\bigr)`$. If $`\|P^{(l)}\|_{𝒢,\rho_l}\le2C_1a`$, then $`\|F_l\|_{𝒢,\rho_l}\le C4^{-l}a`$ by Lemma 3.7(b), and $`\|\Delta_l\|_{𝒢,\rho_{l+1}}\le C\delta_l^{-C}4^{-l}a^2`$ by Lemma 3.6. The sum over $`l`$ is at most $`Ca^2`$. So for small $`a`$ $`\|P^{(i)}\|_{𝒢,\rho_i}\le2C_1a`$ for all $`i`$ by induction; the limit exists for every fixed $`\lambda`$, and it has the same bound with $`\rho_\infty`$; as the $`c_k(P^{(i)},\lambda')`$ are bounded and unique, they converge for every fixed $`\lambda'`$ to $`c_k(P^{(\infty)},\lambda')`$.

*(2) The order.* By Lemmas 3.6 and 3.7 all $`P^{(i)}`$ and $`\Delta_i`$ have the order $`\mu`$. *We claim that $`P^{(\infty)}`$ has the order $`\mu+1`$.* Let $`\lambda'`$ be non-diagonal, $`2^s\le𝗊(\lambda')<2^{s+1}`$. By (3.12) with $`i\to\infty`$ and Lemma 3.7(a) $`c_k(P^{(\infty)},\lambda')=\sum_{l\ge s}c_k(\Delta_l,\lambda')`$. We consider a scheme $`𝕋`$ in $`\Delta_l`$, $`l\ge s`$, as in the proof of Lemma 3.6. It has at least one vertex $`w`$ of $`F_l`$. Suppose that no vertex of $`F_l`$ is a path vertex. Then, by the proof of Lemma 3.6, $`\lambda_w`$ does not depend on $`h`$, and all its letters are $`\le(r-2)v(\lambda')\le𝗊(\lambda')<2^{s+1}\le2^{l+1}`$; but if the scheme contributes, then $`\lambda_w\in𝒮_l`$, and $`\lambda_w`$ has letters $`\ge\Gamma4^l>2^{l+1}`$. This is impossible. So there is a path vertex $`w`$ of $`F_l`$, and by Lemma 3.7(b) the function $`g_w`$ has a zero of order $`\ge\mu+1`$ at $`0`$ (it vanishes identically if $`\lambda'_w`$ is diagonal). By (3.8) $`c_k(\Delta_l,\lambda')=0`$ for $`k\le\mu`$.

*(3) The norm with $`V_1`$.* All vertices of $`F_l`$ are good, because $`|D|\ge\frac12w_1(k)`$. Let $`A_i=|P^{(i)}|_{V_1,e^{-1}\rho_i}`$. We decompose $`\widetilde\Delta_l(\lambda)`$ into the contributions of the trees which satisfy the first alternative in Lemma 3.4(a), and the others. For the first ones $`V_1(\lambda(T))\le2R^2\prod_vV_1(\lambda_v)`$, and Lemma 3.1 bounds their part of $`|\Delta_l|_{V_1,e^{-1}\rho_{l+1}}`$ by $`C\delta_l^{-C}4^{-l}A_l^2`$, as long as $`A_l\le2a`$ ($`a`$ small). For the others there is a vertex $`v`$ of $`F_l`$ with $`\langle i_1(\lambda)\rangle\le w_1(k(\lambda_v))\le2|D(\lambda_v)|`$, and by Lemma 3.8(a)

```math
V_1(\lambda)\le\max\Bigl(1,\frac{\langle i_1(\lambda)\rangle}{v_1(\lambda)}\Bigr)\le2R^22^{-l}|D(\lambda_v)|\le2R^2\,2^{-l}D_l\prod_w\frac{|D(\lambda_w)|}{D_l},
```

the product over all vertices of $`F_l`$. As $`|F_l|_{|D|/D_l,\rho_l}\le D_l^{-1}|P^{(l)}|_{\rho_l}`$, Lemma 3.1 with $`𝔴_0=1`$, $`𝔴_1=|D|/D_l`$ bounds their part by $`C2^{-l}D_l\cdot\delta_l^{-C}D_l^{-1}a^2=C\delta_l^{-C}2^{-l}a^2`$. So $`A_i\le a+Ca^2+\sum_{l<i}C\delta_l^{-C}4^{-l}A_l^2`$, and $`A_i\le2a`$ for all $`i`$, if $`a`$ is small.

*(4) The norm with $`V_2`$.* Let $`A_i'=|P^{(i)}|_{V_2,e^{-2}\rho_i}`$. The trees with the first alternative in Lemma 3.4(b) are treated as in (3), as long as $`A_l'\le2a`$ ($`a`$ small). For the trees with the second or the third alternative there are vertices $`v`$ of $`F_l`$, or $`v,v'`$ ($`v'`$ of $`F_l`$), with

```math
\langle i_1(\lambda)\rangle\le2w_1(k(\lambda_v))\le4|D(\lambda_v)|\quad\text{or}\quad\langle i_1(\lambda)\rangle\le2\langle i_2(\lambda)\rangle V_1(\lambda_v)\le8|D(\lambda_{v'})|V_1(\lambda_v). \qquad(3.13)
```

If $`v_2(\lambda)\ge2^l/(2R^2)`$, then $`V_2(\lambda)\le16R^22^{-l}D_l\prod_w(|D(\lambda_w)|/D_l)\prod_vV_1(\lambda_v)`$ (first product over the vertices of $`F_l`$, second one over all vertices), and Lemma 3.1 with $`𝔴_0=V_1`$, $`𝔴_1=V_1|D|/D_l`$ bounds the contribution of these trees to $`|\Delta_l|_{V_2,e^{-2}\rho_{l+1}}`$ by $`C\delta_l^{-C}2^{-l}a^2`$, because $`|P^{(l)}|_{V_1,e^{-1}\rho_l}\le2a`$ by (3). If $`v_2(\lambda)<2^l/(2R^2)`$, we use $`V_2(\lambda)\le\langle i_1(\lambda)\rangle`$ and (3.13). By Lemma 3.1 the contribution of the trees with $`n\ge2`$ vertices of $`F_l`$ is at most $`C\delta_l^{-C}D_l\cdot D_l^{-2}a^3`$. For the trees with $`n=1`$ the last assertion of Lemma 3.1, with $`𝔴_0=V_1`$, $`𝔴_1=V_1|D|`$, and $`\sup_{|\lambda|=r}V_1|\widetilde P^{(l)}|\le2a(e^{-1}\rho_\infty)^{2-r}`$ show that their contribution to $`V_2(\lambda)|\widetilde\Delta_l(\lambda)|`$ is at most

```math
C|\lambda|^C(e^{-1}\rho_\infty)^{2-|\lambda|}a^2\,𝟏_{\{y\le2^l\le2(|\lambda|+2)y\text{ for one of the three numbers }y=\langle i_1\rangle,\langle i_2\rangle,||i_1|-|i_2||\}} .
```

For given $`\lambda`$ this happens for at most $`C|\lambda|`$ values of $`l`$. So the sum over $`l`$ of these numbers is at most $`C|\lambda|^{C}(e^{-1}\rho_\infty)^{2-|\lambda|}a^2`$. As $`e^{-2}\rho_i\le e^{-1/2}\cdot e^{-1}\rho_\infty`$ and $`\sum_rr^Ce^{-(r-2)/2}\le C`$, (3.12) gives $`A'_i\le a+Ca^2+\sum_{l<i}C\delta_l^{-C}4^{-l}A_l'^2`$, and $`A'_i\le2a`$ for all $`i`$, if $`a`$ is small.

We carry out six symbolic sweeps, starting with $`P^0`$, which has the order $`0`$. The result has the order $`6`$. In each sweep the radius decreases by a fixed factor, and the bounds of the norms are multiplied by constants.

*Step 2: $`p`$ sweeps in $`w_1`$.* Now we start with a function $`P^{(0)}`$ of the order $`6`$. Let $`N_0=N_0(p)`$ be a large power of $`2`$, $`N_j=2^jN_0`$, $`\delta_j=\frac1{20}(j+1)^{-2}`$, and $`𝒮_j=\{\lambda\inℛ:N_j\le w_1(k(\lambda))<2N_j\}`$, $`j\ge0`$. If $`P^{(j)}`$ has been defined, let $`F_j=\sum_{\lambda\in𝒮_j}\frac1{\mathrm iD(\lambda)}P_\lambda^{(j)}X^\lambda`$, and let $`P^{(j+1)}=P^{(j)}-P^{(j)}_{𝒮_j}+\Delta_j`$ be the result of (3.11). By Lemma 3.2(b) $`|D|\ge\frac12w_1(k)\ge\frac12N_j`$ on $`𝒮_j`$, so all vertices of $`F_j`$ are good. The result of the sweep is $`P^{(\infty)}=\lim P^{(j)}`$. For every $`\lambda`$ and $`j`$

```math
|\widetilde P^{(j)}(\lambda)|\le|\widetilde P^{(0)}(\lambda)|+\sum_{l< j}|\widetilde\Delta_l(\lambda)|,\qquad\widetilde P^{(\infty)}(\lambda)=\sum_{l\ge j}\widetilde\Delta_l(\lambda)\ \text{ if }\lambda\in𝒮_j . \qquad(3.14)
```

*(1) The norms with $`𝔴=W^{p'}`$, $`0\le p'\le p`$.* Let $`|P^{(0)}|_{𝔴,\rho_0}\le a\le1`$, $`\rho_{j+1}=e^{-3\delta_j}\rho_j`$; so $`\rho_j\ge\rho_\infty\ge e^{-1/2}\rho_0`$. By Lemma 3.3 $`𝔴(\lambda(T))\le R^{2p}\prod_v𝔴(\lambda_v)`$. If $`|P^{(j)}|_{𝔴,\rho_j}\le2a`$, then $`|F_j|_{𝔴,\rho_j}\le4a/N_j`$, and Lemma 3.1 gives

```math
|\Delta_j|_{𝔴,\rho_{j+1}}\le C\delta_j^{-C}N_j^{-1}a^2,\qquad\text{and the terms with }n\ge2\text{ in (3.11) contribute at most }C\delta_j^{-C}N_j^{-2}a^3. \qquad(3.15)
```

For $`N_0`$ large $`\sum_jC\delta_j^{-C}N_j^{-1}\le\frac12`$, so by induction $`|P^{(j)}|_{𝔴,\rho_j}\le2a`$ for all $`j`$.

*(2) From $`W^{p'}`$ to $`W^{p'+1}`$.* If $`w_1(k(\lambda))<N_0`$, then $`W(\lambda)\le N_0^{1/2}`$. If $`\lambda\in𝒮_j`$, then $`W(\lambda)\le(2N_j)^{1/2}`$, and by (3.14), (3.15) the contribution of all these $`\lambda`$ to $`|P^{(\infty)}|_{W^{p'+1},\rho_\infty}`$ is at most $`\sum_l(2N_l)^{1/2}C\delta_l^{-C}N_l^{-1}a^2\le Ca^2`$. For all other $`\lambda`$ $`W=1`$ or $`w_1(k(\lambda))<N_0`$. So $`|P^{(\infty)}|_{W^{p'+1},\rho_\infty}\le Ca`$.

*(3) The norm with $`V_1`$.* Let $`|P^{(0)}|_{V_1,\rho_0}\le a`$, and $`A_j=|P^{(j)}|_{V_1,e^{-1}\rho_j}`$. We decompose $`\widetilde\Delta_l(\lambda)`$ into the contributions of the trees which satisfy the first alternative in Lemma 3.4(a), and the others. For the first ones $`V_1(\lambda(T))\le2R^2\prod_vV_1(\lambda_v)`$, and Lemma 3.1 bounds their part of $`|\Delta_l|_{V_1,e^{-1}\rho_{l+1}}`$ by $`C\delta_l^{-C}N_l^{-1}A_l^2`$, as long as $`A_l\le1`$. For the others $`V_1(\lambda)\le\langle i_1(\lambda)\rangle\le w_1(k(\lambda_v))<2N_l`$. By (1) with $`p'=0`$ $`\sup_{|\lambda|=r}|\widetilde P^{(l)}(\lambda)|\le2a\rho_\infty^{2-r}`$. So by the last remark before the proof of Lemma 3.1 (with all weights $`1`$) the terms with $`n=1`$ in $`V_1(\lambda)|\widetilde\Delta_l(\lambda)|`$ are bounded by

```math
C\,|\lambda|^3\,\rho_\infty^{2-|\lambda|}\,a^2\,\frac{\langle i_1(\lambda)\rangle}{N_l}\,𝟏_{\{\langle i_1(\lambda)\rangle<2N_l\}},
```

and the sum over $`l`$ of these numbers is at most $`C|\lambda|^3\rho_\infty^{2-|\lambda|}a^2`$. The terms with $`n\ge2`$ are at most $`2N_l`$ times the bound in (3.15), and the sum over $`l`$ is again bounded by $`Ca^2`$. As $`e^{-1}\rho_j\le e^{-1/2}\rho_\infty`$ and $`\sum_rr^3e^{-(r-2)/2}\le C`$, (3.14) gives $`A_j\le a+Ca^2+\sum_{l<j}C\delta_l^{-C}N_l^{-1}A_l^2`$. For $`N_0`$ large and $`a`$ small it follows that $`A_j\le2a`$ for all $`j`$.

*(4) The norm with $`V_2`$.* Let $`|P^{(0)}|_{V_2,\rho_0}\le a`$, and $`A'_j=|P^{(j)}|_{V_2,e^{-2}\rho_j}`$. The trees with the first two alternatives in Lemma 3.4(b) are treated as in (3). For the trees with the third alternative

```math
V_2(\lambda)\le\langle i_1(\lambda)\rangle\le2\langle i_2(\lambda)\rangle\,V_1(\lambda_v),\qquad\langle i_2(\lambda)\rangle\le2w_1(k(\lambda_{v'}))<4N_l.
```

By (3) $`\sup_{|\lambda|=r}V_1(\lambda)|\widetilde P^{(l)}(\lambda)|\le2a(e^{-1}\rho_\infty)^{2-r}`$. Therefore, by the last remark before the proof of Lemma 3.1 with $`𝔴_0=𝔴_1=V_1`$, the terms with $`n=1`$ contribute to $`V_2(\lambda)|\widetilde\Delta_l(\lambda)|`$ at most $`C|\lambda|^3(e^{-1}\rho_\infty)^{2-|\lambda|}a^2\langle i_2(\lambda)\rangle N_l^{-1}𝟏_{\{\langle i_2(\lambda)\rangle<4N_l\}}`$, and the sum over $`l`$ is at most $`C|\lambda|^3(e^{-1}\rho_\infty)^{2-|\lambda|}a^2`$; the terms with $`n\ge2`$ are again harmless. As in (3) we get $`A'_j\le2a`$.

*(5) The class $`𝒢`$.* Let $`\|P^{(0)}\|_{𝒢,\rho_0}\le a`$. As in (3.12) we have $`P^{(j)}=P^{(0)}-P^{(0)}_{𝒮_0\cup\dots\cup𝒮_{j-1}}+\sum_{l<j}(\Delta_l-(\Delta_l)_{𝒮_{l+1}\cup\dots\cup𝒮_{j-1}})`$, and the unions which occur here are sets of the kind considered in Lemma 3.7(c). So, as long as the functions have the order $`6`$, $`\|P^{(j)}\|_{𝒢,\rho_j}\le C_1(a+\sum_{l<j}\|\Delta_l\|_{𝒢,\rho_{l+1}})`$, $`\|F_l\|_{𝒢,\rho_l}\le CN_l^{-1}\|P^{(l)}\|_{𝒢,\rho_l}`$, and by Lemma 3.6 $`\|\Delta_l\|_{𝒢,\rho_{l+1}}\le C\delta_l^{-C}N_l^{-1}\|P^{(l)}\|^2_{𝒢,\rho_l}`$, if $`a`$ is small. By Lemmas 3.6 and 3.7(c) all functions $`P^{(j)},F_j,\Delta_j`$ have the order $`6`$. By induction $`\|P^{(j)}\|_{𝒢,\rho_j}\le2C_1a`$ for all $`j`$.

*Conclusion.* We start with the result of Step 1, which has the order $`6`$, and carry out $`p`$ sweeps. In each of them the radius decreases by a fixed factor and the bounds for the norms with the weights $`1`$, $`W^{p'}`$, $`V_2`$ and for the norm of $`𝒢`$ are multiplied by constants, while $`p'`$ increases by $`1`$. If $`\varepsilon_1`$ is small enough, all smallness conditions are satisfied. All sets $`𝒮`$ which were used satisfy $`𝒮=\bar{𝒮}=𝖲𝒮`$, and $`D(\bar\lambda)=-D(\lambda)`$, $`D(𝖲\lambda)=D(\lambda)`$; so all Hamiltonians are real and invariant under $`𝖲`$. ∎


### 3.7 The transformation

For $`M'\ge8`$ and $`\varpi>0`$ let $`𝔻_{M',\varpi}`$ be the set of the (complex) points $`(u,\bar u)`$ with $`|X_{𝔫}|\le\varpi\langle𝔫\rangle^{-M'/2}`$ for all letters $`𝔫=(n,\pm)`$, $`n\inℤ`$, with the norm $`\sup_{𝔫}\langle𝔫\rangle^{M'/2}|X_{𝔫}|`$. The function $`𝒩`$ and the functions $`P`$, $`P'`$ of Proposition 3.9 are holomorphic on this set, if $`\varpi`$ is small.

**Lemma 3.10.** *In the situation of Proposition 3.9 let $`M'\ge8`$. There are $`c'\in(0,1)`$ and $`C'\ge1`$, which depend only on $`p`$ and $`M'`$, such that for $`0<\varpi\le c'\rho`$ and $`|m|<1`$ the infinite compositions in Proposition 3.9 converge uniformly on $`𝔻_{M',2\varpi}`$. The maps $`\Xi`$ and $`\Xi^{-1}`$ are defined and holomorphic on $`𝔻_{M',2\varpi}`$, with values in $`𝔻_{M',3\varpi}`$, $`(𝒩+P)\circ\Xi=𝒩+P'`$ on $`𝔻_{M',2\varpi}`$, and*

```math
|\Xi_{𝔫}-X_{𝔫}|,\ |(\Xi^{-1})_{𝔫}-X_{𝔫}|\le C'(\varpi/\rho)^2\,\varpi\,\langle𝔫\rangle^{-M'/2-1}.
```

*Moreover $`\Xi\circ\Xi^{-1}=\Xi^{-1}\circ\Xi=\mathrm{id}`$ on $`𝔻_{M',\varpi}`$. For $`|m|\le\frac12`$ the function of $`(u;m)`$ which these transformations add to $`\theta_*`$ is bounded there by $`C'\varpi^4\rho^{-2}`$.*

*Proof.* Let $`F`$ be one of the generating functions: $`F=F_{(1)}`$, or $`F=F_i`$ in one of the symbolic sweeps, or $`F=F_j`$ in one of the sweeps of Step 2. By (1) and (3) in the two parts of the proof of Proposition 3.9 $`|\widetilde F_{(1)}(\lambda)|\le\varepsilon\rho^{2-|\lambda|}/|D(\lambda)|`$, $`|\widetilde F_i(\lambda)|\le C\varepsilon(c\rho)^{2-|\lambda|}|D(\lambda)|^{-1}\min(1,V_1(\lambda)^{-1})`$ with $`|D(\lambda)|\ge\max(D_i,\frac12w_1(k(\lambda)))`$, and $`|\widetilde F_j(\lambda)|\le CN_j^{-1}\varepsilon(c\rho)^{2-|\lambda|}\min(1,V_1(\lambda)^{-1})`$. Consider

```math
\partial_{X_{𝔫}}F=\sum_rr\sum_\varkappa\widetilde F(𝔫+\varkappa)X^\varkappa
```

on $`𝔻_{M',3\varpi}`$, where $`\varkappa`$ runs over the $`(r-1)`$-tuples of letters. Let $`\lambda=𝔫+\varkappa`$, $`n`$ the mode of $`𝔫`$.

(A) *Terms with $`k_n(\lambda)\neq0`$.* By (2.5) $`\varkappa`$ contains a letter $`𝔠`$ with $`\langle𝔠\rangle\ge\langle n\rangle/r`$, and $`𝔠`$ is determined by the other letters of $`\varkappa`$. Since $`\sum_{𝔠}\langle𝔠\rangle^{-M'/2}\le C`$, $`\sum_\varkappa|X^\varkappa|\le r^{1+M'/2}(C\varpi)^{r-1}\langle n\rangle^{-M'/2}`$. For $`F_j`$ we have $`\langle n\rangle\le w_1(k(\lambda))<2N_j`$, so for $`\varpi\le c'\rho`$ these terms are bounded by $`C'N_j^{-1}𝟏_{\{\langle n\rangle<2N_j\}}(\varpi/\rho)^2\varpi\langle n\rangle^{-M'/2}`$, and the sum over $`j`$ is at most $`C'(\varpi/\rho)^2\varpi\langle n\rangle^{-M'/2-1}`$. For the functions $`F_i`$ of a symbolic sweep we have $`|D(\lambda)|^{-1}\le2/\langle n\rangle`$. As the sets $`𝒮_i`$ are disjoint, for every $`\varkappa`$ at most one of the functions $`F_i`$ contributes, and the sum over $`i`$ has the same bound. For $`F_{(1)}`$ and good $`\lambda`$ we have the gain $`|D|^{-1}\le8/\langle n\rangle`$, and for bad $`\lambda`$ all letters of $`\varkappa`$ are $`\ge\frac12\langle n\rangle`$, which gives more than the factor $`\langle n\rangle^{-1}`$.

(B) *Terms with $`k_n(\lambda)=0`$.* They do not occur in $`F_{(1)}`$. Then $`\varkappa=\bar{𝔫}+\varkappa'`$, and $`|X_{\bar{𝔫}}|\le3\varpi\langle n\rangle^{-M'/2}`$. If $`n=i_1(\lambda)`$, then $`V_1(\lambda)^{-1}\le v_1(\lambda)/\langle n\rangle\le\langle n\rangle^{-1}\sum_{𝔠\in\varkappa'}\langle𝔠\rangle`$, and $`\sum_{𝔠}\langle𝔠\rangle^{1-M'/2}\le C`$. If $`n`$ is a simple pair different from $`i_1(\lambda)`$, then $`\varkappa'`$ contains the two letters of $`i_1(\lambda)`$, $`\langle i_1(\lambda)\rangle\ge\langle n\rangle`$. If $`n`$ is not a simple pair, $`\varkappa'`$ contains another letter of mode $`n`$. In all cases the sum over $`\varkappa'`$ has an additional factor $`\le C\langle n\rangle^{-1}`$. Because of the factor $`N_j^{-1}`$, and because the sets $`𝒮_i`$ are disjoint, the sums over $`j`$ and over $`i`$ are again at most $`C'(\varpi/\rho)^2\varpi\langle n\rangle^{-M'/2-1}`$.

So the sum over all generating functions of the bounds of $`|\partial_{X_{\bar{𝔫}}}F|`$ is at most $`C'(\varpi/\rho)^2\varpi\langle n\rangle^{-M'/2-1}\le\frac14\varpi\langle n\rangle^{-M'/2}`$ for $`\varpi\le c'\rho`$. Moreover (omit the gain $`\langle n\rangle^{-1}`$) $`|\partial_{X_{\bar{𝔫}}}F|\le C'\eta_F(\varpi/\rho)^2\varpi\langle n\rangle^{-M'/2}`$ with $`\eta_{F_i}=4^{-i}`$, $`\eta_{F_j}=N_j^{-1}`$. Hence the successive flows, for complex times $`|t|\le2`$, starting in $`𝔻_{M',5\varpi/2}`$, stay in $`𝔻_{M',3\varpi}`$, and the total displacement is bounded as asserted; the same is true for the inverse maps in the reversed order. By Cauchy's estimates the derivatives of the finite compositions are bounded by $`2`$ on $`𝔻_{M',9\varpi/4}`$, so the infinite compositions converge uniformly because of $`\sum\eta_F<\infty`$, and so do their inverses. The identity $`\Xi\circ\Xi^{-1}=\Xi^{-1}\circ\Xi=\mathrm{id}`$ is true for the finite compositions; these and their inverses converge uniformly on $`𝔻_{M',2\varpi}`$, map $`𝔻_{M',\varpi}`$ into $`𝔻_{M',3\varpi/2}`$, and have derivatives bounded by $`2`$; so it is true on $`𝔻_{M',\varpi}`$. (For the composition of the $`7+p`$ maps $`\Xi_0,\dots,\Xi_{6+p}`$ the convergence is needed on a slightly larger set than $`𝔻_{M',2\varpi}`$, for example on $`𝔻_{M',9\varpi/4}`$; the proof gives it with a smaller $`c'`$.)

Let $`G`$ be $`𝒩`$ or one of the functions $`P,P^{(i)},P^{(j)}`$. On $`𝔻_{M',3\varpi}`$ the series of $`G`$ and the series for $`\{G,F\}`$ converge absolutely, if $`c'`$ is small, and $`\frac d{dt}G\circ\varphi_F^t=\{G,F\}\circ\varphi_F^t`$. As $`t\mapsto G\circ\varphi_F^t`$ is holomorphic for $`|t|<2`$, $`G\circ\varphi_F^1=\sum_n\frac1{n!}\mathrm{ad}_F^nG`$. So (3.11) holds as an identity of functions, and $`(𝒩+P^{(i)})\circ\varphi^1_{F_i}=𝒩+P^{(i+1)}`$. In each sweep the coefficients of $`P^{(i)}`$ converge to those of $`P^{(\infty)}`$, and $`|P^{(i)}|_{c\rho}\le C\varepsilon`$; so $`P^{(i)}\to P^{(\infty)}`$ pointwise on $`𝔻_{M',3\varpi}`$. This gives $`(𝒩+P)\circ\Xi=𝒩+P'`$. The last assertion follows from $`\dot\theta_*=\partial_mF`$, Cauchy's estimate in $`m`$, and $`\sum_F\sup|F|\le C'\varpi^4\rho^{-2}`$, which is proved in the same way. ∎

### 3.8 Application to (1.1), and the actions of high modes

*Fixed numbers.* From now on

```math
q=10^8,\qquad p=4q,\qquad M\ge M_0:=10^{15} .
```

By Lemma 2.1 $`P_{\rm red}`$ (without the terms of degree $`0`$) satisfies the assumptions of Proposition 3.9, and $`|P_{\rm red}|_\rho\le C(f)\rho^2`$ for $`\rho\le1`$. We choose $`\rho=\rho_0(f)`$ so small that Proposition 3.9 can be applied with $`p=4q`$, and get

```math
\begin{gathered}K\circ\Xi=𝒩+P'+(\text{a function of }m),\\ |\widetilde P'(\lambda)|\le C_0^{|\lambda|}\min\bigl\{1,\ W(\lambda)^{-4q},\ V_2(\lambda)^{-1}\bigr\},\quad b_r(P')\le C_0^r,\quad|m|<1,\end{gathered} \qquad(3.16)
```

with $`C_0=C_0(f)`$; *the monomials of $`P'`$ satisfy (2.5), those of degree $`4`$ are $`-\frac12\beta(m)\sum_n|u_n|^4`$, $`\beta(m)=b+O(m)`$, all others have degree $`\ge6`$; $`P'`$ is real and invariant under $`𝖲`$, and it has the order $`6`$.* Lemma 3.10 holds for $`\Xi=\Xi(\cdot;m)`$ with $`\varpi\le c'(f,M')`$, and constants which depend on $`f`$ and $`M'`$.

**The resonances of the Dirichlet problem.** Let $`\kappa=\pm(𝐞_a+𝐞_b-𝐞_c-𝐞_d)\inℤ^{ℕ}\setminus\{0\}`$, where $`𝐞_j`$ are the unit vectors, with $`a^2+b^2=c^2+d^2`$. Such a $`\kappa`$ is called a *quadruple*. After a change of the names and of the sign

```math
\kappa=𝐞_a+𝐞_b-𝐞_c-𝐞_d,\qquad1\le a< c\le d< b,\qquad a^2+b^2=c^2+d^2, \qquad(3.17)
```

(the smallest of the four numbers is called $`a`$), and we write $`a=a(\kappa)`$. For example $`1^2+7^2=5^2+5^2`$, $`1^2+8^2=4^2+7^2`$. Let $`z_j=j^{-2}`$ and $`\kappa\cdot z=\sum\kappa_jz_j`$.

**Lemma 3.11.** *Let $`\kappa`$ be as in (3.17).*

*(a) For every $`C^2`$-function $`G`$ on* $`[a^2,b^2]`$

```math
\sum_j\kappa_jG(j^2)=\int_0^{c^2-a^2}\!\!\int_0^{d^2-a^2}G''(a^2+x+y)\,dy\,dx.
```

*In particular $`\kappa\cdot z>0`$ and $`0<\sum_j\kappa_jj^{-4}\le3a^{-2}\,\kappa\cdot z`$. Moreover $`\kappa\cdot z=\frac{(a^2+b^2)(c^2-a^2)(d^2-a^2)}{a^2b^2c^2d^2}\ge\frac12a^{-4}`$.*

*(b) Let $`\lambda'`$ be a diagonal multiset of $`r-2`$ letters, and $`𝗊=𝗊(\lambda')`$. Then*

```math
\Bigl|\sum_{j\ge1}\kappa_j\bigl(P'_{\lambda'}(j)+P'_{\lambda'}(-j)\bigr)\Bigr|\le40\,C_0^r\,𝗊^{8}\,\kappa\cdot z .
```

*Proof.* (a) As $`b^2=a^2+(c^2-a^2)+(d^2-a^2)`$, the formula holds. For $`G(t)=1/t`$ and $`G(t)=1/t^2`$ we have $`G''=2t^{-3}`$ and $`G''=6t^{-4}\le3a^{-2}\cdot2t^{-3}`$. With $`\sigma=a^2+b^2`$, $`\kappa\cdot z=\sigma(c^2d^2-a^2b^2)/(a^2b^2c^2d^2)`$, and $`c^2d^2-a^2b^2=c^2(\sigma-c^2)-a^2(\sigma-a^2)=(c^2-a^2)(d^2-a^2)`$. As $`\sigma>b^2`$ and $`c,d\ge a+1`$, $`\kappa\cdot z\ge a^{-2}\bigl(1-\frac{a^2}{(a+1)^2}\bigr)^2`$, and $`1-\frac{a^2}{(a+1)^2}=\frac{2a+1}{(a+1)^2}\ge\frac3{4a}`$; $`\frac9{16}>\frac12`$.

(b) Let $`B=C_0^r`$, and let $`c_0,\dots,c_5`$ be the numbers in (3.6) for $`P'`$ and $`\lambda'`$. For $`|h|>v(\lambda')`$ the mode $`h`$ is the largest simple pair of $`\lambda=\lambda'\cup\{(h,\pm)\}`$, and $`V_2(\lambda)\ge V_1(\lambda)=|h|/v(\lambda')`$. So $`P'_{\lambda'}(h)\to0`$ for $`|h|\to\infty`$ by (3.16), and therefore $`c_0=0`$. As the $`c_k`$ are the same for $`h=j`$ and $`h=-j`$,

```math
\bigl|P'_{\lambda'}(j)+P'_{\lambda'}(-j)-2c_2j^{-2}-2c_4j^{-4}\bigr|\le2B\,𝗊^{12}j^{-6}. \qquad(3.18)
```

If $`a\ge𝗊^2`$, the sum in (b) is by (a) at most $`2B𝗊^4\kappa\cdot z+2B𝗊^8\cdot3a^{-2}\kappa\cdot z+8B𝗊^{12}a^{-6}`$, and $`a^{-2}\le𝗊^{-4}`$, $`a^{-6}\le2a^{-2}\,\kappa\cdot z\le2𝗊^{-4}\kappa\cdot z`$. If $`a<𝗊^2`$, the sum is at most $`8B\le16Ba^4\kappa\cdot z\le16B𝗊^8\kappa\cdot z`$. ∎

*The symmetry $`h\mapsto-h`$ is essential here*: a term $`c_1h^{-1}`$ which does not cancel would contribute a multiple of $`\sum\kappa_jj^{-1}`$, and by (a) with $`G(t)=t^{-1/2}`$ this sum is at least $`\frac38a\,\kappa\cdot z`$, much larger than $`\kappa\cdot z`$ if $`a`$ is large. An expansion is necessary, instead of a bound for the size of the coefficients, because $`\kappa\cdot z`$ is much smaller than $`a^{-2}`$ for the quadruples with $`c-a\ll a`$. At odd points there are also functions of the actions in which the action $`I_j`$ comes from the pair $`\{(h,+),(-h,-)\}`$, $`|h|=j`$; they are considered in Lemma 5.4.

**Lemma 3.12.** *The terms with $`|\lambda|=6`$ and $`k(\lambda)=0`$ in $`P'`$ are*

```math
-\tfrac12\hat b(m)^2\sum_{a,h\inℤ,\,a\ne h}\frac{|u_a|^4|u_h|^2}{(a-h)^2}+\hat b_6(m)\sum_{a\inℤ}|u_a|^6,\qquad\hat b(m)=b+O(m),\quad\hat b_6(m)=O(1).
```

(For $`m=0`$ the first sum is a part of a formula of Bernier, Faou and Grébert, see Section 12.)

*Proof.* By Proposition 3.9 these are the terms with $`k=0`$ of degree $`6`$ in $`P_{\rm red}`$, and those of $`\frac12\{Q,F\}`$, $`Q=P_{(4)}`$, $`F=F_{(1)}`$. A monomial of degree $`6`$ with $`k=0`$ without simple pairs is $`|u_a|^6`$; this is the contribution of $`P_{\rm red}`$. By the proof of Lemma 2.1 the coefficient of $`u^\alpha\bar u^\beta`$, $`|\alpha|=|\beta|=2`$, $`\alpha\neq\beta`$, in $`P_{\rm red}`$ is a function of $`m`$ divided by $`\alpha!\beta!`$. Therefore $`Q=\frac12\hat b\sum'u_au_{a'}\bar u_c\bar u_{c'}`$, where $`\sum'`$ is the sum over the quadruples of integers with $`a+a'=c+c'`$, $`\{a,a'\}\ne\{c,c'\}`$, and $`\hat b=\hat b(m)=b+O(m)`$ (for $`d=1`$, $`\hat b=b`$ by $`\frac b2⨍|u|^4`$). Put

```math
G_n=\sum_{a+a'-c=n,\ n\notin\{a,a'\}}u_au_{a'}\bar u_c,\qquad G^D_n=\sum_{a+a'-c=n,\ n\notin\{a,a'\}}\frac{u_au_{a'}\bar u_c}{n^2+c^2-a^2-a'^2}.
```

For $`X^\lambda=u_au_{a'}\bar u_c\bar u_n`$ we have $`D(\lambda)=n^2+c^2-a^2-a'^2`$. So $`\partial_{\bar u_n}Q=\hat bG_n`$, $`\partial_{u_n}Q=\hat b\bar G_n`$, $`\partial_{\bar u_n}F=-\mathrm i\hat bG_n^D`$, $`\partial_{u_n}F=\mathrm i\hat b\bar G_n^D`$, and $`\frac12\{Q,F\}=-\frac{\mathrm i}2\sum_n(-\mathrm i\hat b^2\bar G_nG_n^D-\mathrm i\hat b^2G_n\bar G_n^D)=-\hat b^2\mathrm{Re}\,\sum_n\bar G_nG_n^D`$. A product of a term $`\bar u_a\bar u_{a'}u_c`$ of $`\bar G_n`$ and a term $`u_{\tilde a}u_{\tilde a'}\bar u_{\tilde c}`$ of $`G_n^D`$ has $`k=0`$ if and only if $`\{a,a',\tilde c\}=\{\tilde a,\tilde a',c\}`$ as multisets. As $`n\notin\{a,a'\}`$ and $`a+a'-c=n`$, $`c\notin\{a,a'\}`$, and in the same way $`\tilde c\notin\{\tilde a,\tilde a'\}`$; so $`\tilde c=c`$ and $`\{\tilde a,\tilde a'\}=\{a,a'\}`$. For $`n=a+a'-c`$ we have $`n^2+c^2-a^2-a'^2=2(c-a)(c-a')`$. Hence the part with $`k=0`$ is

```math
-\hat b^2\sum_{a\ne a',\ c\notin\{a,a'\}}\frac{|u_a|^2|u_{a'}|^2|u_c|^2}{(c-a)(c-a')}-\frac{\hat b^2}2\sum_{a\ne c}\frac{|u_a|^4|u_c|^2}{(c-a)^2},
```

where the first sum is over ordered pairs $`(a,a')`$. For three different modes $`x,y,z`$ the terms of the first sum with $`\{a,a',c\}=\{x,y,z\}`$ have the sum $`2|u_xu_yu_z|^2\bigl(\frac1{(x-y)(x-z)}+\frac1{(y-x)(y-z)}+\frac1{(z-x)(z-y)}\bigr)=0`$. ∎

*The contribution to the frequencies of high modes.* At odd points $`|u_l|^2=\frac12I_{|l|}`$, $`u_0=0`$, and the first term in Lemma 3.12, with its factor $`-\frac12\hat b^2`$, is equal to

```math
𝒵(I)=-\frac{\hat b^2}8\sum_{l\ne j,\ l,j\ge1}I_l^2I_j\Bigl(\frac1{(j-l)^2}+\frac1{(j+l)^2}\Bigr)-\frac{\hat b^2}{32}\sum_{j\ge1}\frac{I_j^3}{j^2}. \qquad(3.19)
```

For $`l<a`$ the function $`G_l(t)=(\sqrt t-l)^{-2}+(\sqrt t+l)^{-2}=2(t+l^2)(t-l^2)^{-2}`$ has on $`[a^2,\infty)`$ an expansion $`\frac2t+\frac{6l^2}{t^2}+\dots`$ in powers of $`1/t`$ with positive coefficients. So by Lemma 3.11(a), *for a quadruple $`\kappa`$ as in (3.17)*

```math
\sum_j\kappa_jG_l(j^2)\ \ge\ 2\,\kappa\cdot z\qquad(1\le l< a). \qquad(3.20)
```

This inequality is the reason why the resonances of the Dirichlet problem do not destroy the iteration: *in the frequencies there is the term $`-\frac18\hat b^2\sum_{l\ne j}I_l^2G_l(j^2)`$, and by (3.20) the contribution of its part with $`l<a`$ to $`\sum_j\kappa_j\partial_{I_j}𝒵`$ is negative for all quadruples (3.17), and its absolute value is not smaller than $`\frac14\hat b^2(\sum_{l<a}I_l^2)\,\kappa\cdot z\ge\frac18\hat b^2(\sum_{l<a}I_l^2)a^{-4}`$.* (For $`a=1`$ this part is empty; there the term $`-\frac12\beta I_a`$ of the frequencies is needed.) If $`f_2\ne0`$, there are further functions of the actions of degree $`6`$ at the odd points, from monomials with $`k\ne0`$, $`\kappa=0`$ (mirrored pairs). For $`f=f_1y+f_2y^2`$ they are $`-3f_2I_hI_lI_{h+l}`$ $`(h<l)`$ and $`-\frac34f_2I_h^2I_{2h}`$. For small $`a`$ they have the same order $`A^2`$ as the main term. Step (2) in the proof of Lemma 6.5 treats them and uses that $`a\ge2^{1.08m_0/M}`$ is large.

---

Next part: [`NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS-3.md`](NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS-3.md) (Section 4).
