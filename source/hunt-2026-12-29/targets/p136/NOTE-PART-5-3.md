# Part 5, third file: the power 6 is sharp in the class (26.1); the better power of the logarithm in Theorems 8(b) and 8′(b); resonances of order eight and integrals of motion (Sections 30.7, 30.8 and 31)

*This is the third of three files which are one text, Part 5 of the note. The first file, [`NOTE-PART-5.md`](NOTE-PART-5.md), contains the introduction, the results (Section 26), the identity for the resonances of order six (Section 27), and Section 32: what is settled and what is open, credits, delicate steps. The second file, [`NOTE-PART-5-2.md`](NOTE-PART-5-2.md), contains the proof of Theorem 11 (Sections 28, 29 and 30.1 to 30.6). Sections 30.7 and 31 are audited in `AUDIT-PART-5-C.md`, Section 30.8 in `AUDIT-PART-5-B.md`; see the beginning of the first file. Text of 31 December 2026, written by an AI agent (Grok Bot using Grok Build). The text is not refereed, and no human has checked it.*

## 30. Proof of Theorem 11 and complements (end: 30.7 and 30.8)

### 30.7 In the class (26.1) the power 6 is sharp

In this subsection the numbers (14.1), (15.1) to (15.41), 15.2 to 15.11, (W1) to (W3), (C1) to (C6), (D1) to (D4) and the Lemmas 15.1 to 15.6 are those of Part 3, and the letters which are introduced there have the same meaning here. In particular $`\omega`$ is a weight, $`\Omega(\varepsilon)`$ is the number (14.1), and $`P`$ is the function (15.3); it is real and homogeneous of degree six, and it contains only resonant monomials.

**Proposition 30.4.** *Let $`d\ge1`$, let $`𝖦`$ be positive definite and $`\lambda\ne0`$. There are $`C_0',c>0`$ and a function $`F\in𝒫(C_0')`$ in dimension $`d`$ **without terms of degree six** such that the system (19.1) has for all small $`\varepsilon`$ solutions for which $`|u_\nu|^2`$, $`\nu=(38,0,\dots,0)`$, changes by at least $`c\,\varepsilon^2`$ within a time $`T`$, where*

1. *$`\|u(0)\|_s\le C\varepsilon`$ and $`T\le\varepsilon^{-6}(\log\frac1\varepsilon)^{805(1+s)}`$ (any $`s\ge1`$, $`C=C(s)`$);*
2. *$`|u_n(0)|\le C\varepsilon e^{-a|n|^\beta}`$ and $`T\le\varepsilon^{-6}\exp(C(\log\frac1\varepsilon)^\beta)`$ (any $`a>0`$, $`0<\beta<1`$, $`C=C(a,\beta)`$);*
3. *$`|u_n(0)|\le C\varepsilon e^{-a|n|}`$ and $`T\le\varepsilon^{-6-142000a}`$ (any $`0<a\le10^{-6}`$, $`C=C(a)`$).*

*The bounds in 1. to 3. for $`u(0)`$ are true for all $`u(t)`$, $`0\le t\le T`$. The numbers $`C_0'`$ and $`c`$ and the function $`F`$ depend only on $`\lambda`$ and $`𝖦`$. How small $`\varepsilon`$ has to be depends on $`\lambda`$ and $`𝖦`$, and on $`s`$ in 1., on $`(a,\beta)`$ in 2., on $`a`$ in 3.*

*Idea.* Theorem 7 of Part 3 gives solutions of a system with the Hamiltonian $`\Lambda+Z_4+P`$. We replace $`P`$ by $`ℳP`$, where $`ℳ=\sum|w_n|^2`$ is the mass, and we add the part $`Z_6`$ of degree six of the normal form of the cubic equation. For $`d=1`$ this is a function of the actions (Proposition 27.2). In the slow system of Part 3 the function $`\frac12|p|^2`$ is then replaced by $`\frac12|p|^2+O(\varepsilon^2)`$, where the correction depends only on $`p`$. The proof in Part 3 does not need the exact form $`\frac12|p|^2`$. It needs that the function is close to $`\frac12|p|^2`$, together with its derivatives up to the second order, and that the momentum $`p_i`$ of the edge $`i`$ is exactly the point of an energy surface with the normal $`v_i`$.

*Proof. Step 1: the function $`F`$ for $`d=1`$, $`𝖦=1`$.* Here all numbers $`\Omega`$ in the sense of Section 20 are integers. By the proof of Lemma 1.1 of Part 1, for $`F=0`$ and $`n_0=3`$, there is a map $`\Phi'=\Phi_2\circ\Phi_3`$ with
```math
H_\lambda\circ\Phi'=\Lambda+Z_4+Z_6+R_8 .
```
$`\Phi_2`$ and $`\Phi_3`$ are the time one maps of real functions $`\chi_2`$ and $`\chi_3`$ of degree four and six with bounded coefficients, $`R_8`$ starts with degree eight, and $`Z_6`$ is the resonant part of the terms of degree six in $`H_\lambda\circ\Phi_2`$, that is, of $`\frac12\{H_4,\chi_2\}+\frac12\{Z_4,\chi_2\}`$. The second bracket has no resonant monomials, because $`Z_4=\lambdaℳ^2-\frac\lambda2\sum|w_n|^4`$ is a function of the actions. So by Proposition 27.2 and the remark after it $`Z_6`$ is a function of the actions. It is known explicitly [BFG, (37) and Lemma 7.2]:
```math
Z_6=-\frac{\lambda^2}2\sum_{a\ne b}\frac{|w_a|^4\,|w_b|^2}{(a-b)^2}.\qquad(30.10)
```
(This follows also from (27.4). The only ordered sextuple with non-trivial quadruples which gives $`|w_a|^4|w_b|^2`$ is $`n=(a,a,b)`$, $`m=(b,a,a)`$, with the coefficient $`\lambda^2/\Omega=-\lambda^2/(2(a-b)^2)`$ in $`\frac12\{H_4,\chi_2\}`$. For three different indices $`a,b,c`$ the sum is a multiple of $`\frac1{(a-c)(b-c)}+\frac1{(a-b)(c-b)}+\frac1{(b-a)(c-a)}=0`$, and for $`|w_a|^6`$ all quadruples are trivial.) Let
```math
H=(\Lambda+Z_4+Z_6+ℳP)\circ\Phi'^{-1}=H_\lambda+F,\qquad F=(ℳP-R_8)\circ\Phi'^{-1}.
```
$`F`$ is real and invariant under translations and gauge transformations, and it starts with degree eight. Its coefficients in degree $`2l`$ are at most $`C^l`$. This is the argument in 4.1 of Part 1, applied to $`\Phi_2`$ and to $`\Phi_3`$. (For $`\Phi_3`$: the part of degree $`2(j+2k)`$ of $`G_{2j}\circ\Phi_3^{\pm1}`$ is $`\frac{(\pm1)^k}{k!}\{\dots\{\{G_{2j},\chi_3\},\chi_3\}\dots,\chi_3\}`$, and by (1.2) of Part 1 its coefficients are at most $`\frac1{k!}\prod_{i<k}6(j+2i)|\chi_3|\cdot|G_{2j}|\le2^{j+k}(12|\chi_3|)^k|G_{2j}|`$; for $`\Lambda`$ one starts with $`\{\Lambda,\chi_3\}`$, whose coefficients are bounded.) So $`F\in𝒫(C_0')`$, and $`F`$ has no terms of degree six. If $`\widehat w(t)`$ is a small solution of the system with the Hamiltonian $`\Lambda+Z_4+Z_6+ℳP`$, then $`\Phi'(\widehat w(t))`$ is a solution for $`H_\lambda+F`$.

*Step 2: the slow system.* Let $`\omega`$ be one of the three weights in the proof of Corollary 7.1 of Part 3, let $`\varepsilon`$ be small and $`\varepsilon_1=\varepsilon^2`$. We take all parameters of 15.4, the set $`E`$, the actions $`J^0`$ and the spaces $`𝒩`$ and $`ℍ=𝒩^\perp`$ **for $`\varepsilon_1`$ in the place of $`\varepsilon`$**. (The hypothesis $`\Omega(\varepsilon_1)\le\varepsilon_1^{-1/10^4}`$ is true for these weights.) Let
```math
\mu_0=\sum_{\nu\in E}J_\nu^0,\qquad\widehat\varepsilon=\mu_0^{-1/4}\,\varepsilon,\qquad\text{so that}\quad\mu_0\,\widehat\varepsilon^{\,4}=\varepsilon_1^2 .\qquad(30.11)
```
By (15.8) the first cell $`𝖢_0`$ contributes at least $`37`$ to $`\mu_0`$, and $`\mu_0\le44\sum_{j\le m}(2^{-j}+\rho)\le132`$ for small $`\varepsilon`$. So $`37\le\mu_0\le132`$ and $`\widehat\varepsilon^{\,2}\le\varepsilon_1`$.

Consider the system with the Hamiltonian $`\Lambda+Z_4+Z_6+ℳP`$. The space $`\{w_\nu=0\ \forall\nu\notin E\}`$ is invariant, because it is invariant for $`P`$ (see 15.4) and $`ℳ,Z_4,Z_6`$ are functions of the actions. On this space we put, as in 15.4, $`w_\nu=\sqrt{I_\nu}\,e^{-i\theta_\nu}`$ and
```math
I_\nu=\widehat\varepsilon^{\,2}J_\nu,\qquad\sigma=-\lambda\widehat\varepsilon^{\,2}t,\qquad\vartheta_\nu=\theta_\nu+\frac{\nu^2+2\lambdaℳ}{\lambda\widehat\varepsilon^{\,2}}\,\sigma .
```
The equations are $`\frac{d\vartheta}{d\sigma}=\partial_J𝖧`$, $`\frac{dJ}{d\sigma}=-\partial_\vartheta𝖧`$ with $`𝖧=\frac12|J|^2-(Z_6+ℳP)/(\lambda\widehat\varepsilon^{\,4})`$. The harmonics $`k`$ of $`P`$ on this space (the active ones) are in $`ℍ`$, so $`J^0+ℍ`$ is invariant. The vector $`(1,\dots,1)`$ is an element of $`𝒩`$. This has two consequences. On $`J^0+ℍ`$ we have $`\sum J_\nu=\mu_0`$, i.e. $`ℳ=\mu_0\widehat\varepsilon^{\,2}`$. And the derivative of the factor $`ℳ`$ in $`ℳP`$ is parallel to $`(1,\dots,1)`$, so its projection to $`ℍ`$ is $`0`$. Hence $`p=J-J^0\inℍ`$ and the orthogonal projection $`x`$ of $`\vartheta`$ to $`ℍ`$ satisfy $`x'=\partial_p𝖧`$, $`p'=-\partial_x𝖧`$ with, up to a constant,
```math
𝖧(p,x)=\tfrac12|p|^2+\widehat\varepsilon^{\,2}\,𝗄(J^0+p)-\varepsilon_1^2\sum_kg_k\prod_\nu(J^0_\nu+p_\nu)^{|k_\nu|/2}\cos(k\cdot x),\qquad𝗄(J)=\frac\lambda2\sum_{a\ne b}\frac{J_a^2J_b}{(a-b)^2}.\qquad(30.12)
```
(Here $`J_a=0`$ for $`a\notin E`$.) The last sum is that of (15.9) with $`\varepsilon_1`$ instead of $`\varepsilon`$. The only new term is $`\widehat\varepsilon^{\,2}\,𝗄`$.

*Truncation.* Let $`\psi\in C^\infty(ℝ)`$, $`\psi=1`$ on $`(-\infty,1]`$ and $`\psi=0`$ on $`[4,\infty)`$. From now on let
```math
𝖧(p,x)=h^*(p)+\sum_kw_k(p)\cos(k\cdot x)\ \text{ on }ℍ\timesℍ,\qquad h^*(p)=\tfrac12|p|^2+\widehat\varepsilon^{\,2}\,\psi(|p|^2)\big(𝗄(J^0+p)-𝗄(J^0)\big),\qquad(30.13)
```
with the functions $`w_k`$ of (15.10) for $`\varepsilon_1`$. By Schur's test the matrix with the entries $`(a-b)^{-2}`$, $`a\ne b`$, has a norm $`\le\frac{\pi^2}3`$ in $`\ell^2`$, so $`\sum_{a\ne b}(a-b)^{-2}|J_aJ'_aJ''_b|\le\frac{\pi^2}3|J|\,|J'|\,|J''|`$. Moreover $`|J^0|^2\le44\sum_{j\le m}(2^{-j}+\rho)^2\le C`$. So for $`|p|\le2`$ the function $`𝗄(J^0+p)`$ and its first and second derivatives are bounded by constants which depend only on $`\lambda`$, and not on the dimension of $`ℍ`$. This gives $`|h^*-\frac12|p|^2|+|\partial_ph^*-p|+|\partial_p^2h^*-\mathrm{Id}|\le C_\lambda\varepsilon_1`$ on $`ℍ`$. With (15.12) for $`\varepsilon_1`$ we get, instead of (15.13),
```math
\big|𝖧-\tfrac12|p|^2\big|+|\partial_p𝖧-p|+|\partial_p^2𝖧-\mathrm{Id}|\le C_\lambda\,\varepsilon_1,\qquad|\partial_x𝖧|\le\varepsilon_1^{3/2}.\qquad(30.14)
```

*Step 3: the orbit.* We go through 15.5 to 15.11 with this function $`𝖧`$. **In this step we write $`\varepsilon`$ instead of $`\varepsilon_1`$**, so that the formulas can be compared with those of Part 3. "Small $`\varepsilon`$" may depend on $`\lambda`$. The list contains all places where $`𝖧`$ is used; everything else is literally unchanged.

1. *15.5, 15.6 and Lemma 15.4* do not contain $`𝖧`$.

2. *15.7, beginning.* By (30.14) the sets $`D_x`$ have the same properties as in Part 3, and (15.26) is true. The statements (i) and (ii) (the principle of Maupertuis and Jacobi) hold for every smooth function $`𝖧`$ with these properties.

3. *The points $`p_i`$.* In the definition of $`h_i`$ we replace $`\frac12|p|^2`$ by $`h^*(p)`$. (30.14) holds in the same way for $`h_i`$; so the second derivatives of $`h_i`$ are between $`0.98`$ and $`1.02`$, and the set $`\{h_i\le𝖤\}`$ is strictly convex. As before let $`p_i`$ be its point where $`p\cdot v_i`$ is maximal. So the two identities
```math
h_i(p_i)=𝖤,\qquad\nabla h_i(p_i)=\mu_iv_i\quad(\mu_i>0)
```
are again **exact**. The two estimates in (15.27) are replaced by the weaker ones
```math
|p_i-\mu_iv_i|\le C_\lambda\,\varepsilon,\qquad\big|\mu_i|v_i|-\tfrac12\big|\le C_\lambda\,\varepsilon,\qquad(30.15)
```
because $`|\nabla h_i(p)-p|\le C_\lambda\varepsilon+C(m+1)^{1/2}\varepsilon^2`$ and $`|h_i(p)-\frac12|p|^2|\le C_\lambda\varepsilon+C(m+1)\varepsilon^2`$. Again $`\mu_i\in[\frac1{11},\frac16]`$.

4. *The estimate (15.28) is still true:* $`|p_i-p_{i-1}|\le C(m+1)^{1/2}2^{-m}+C(m+1)\varepsilon^2`$. This is the only place where a longer new argument is needed (a short one is in item 8). The estimate does not follow from (30.15), and an error of the order $`\varepsilon`$ would be too large in 15.10. Let $`𝖣=h_i-h_{i-1}`$. Here $`h^*`$ cancels, and $`𝖣`$ is a sum of at most $`C(m+1)`$ functions $`\pm w_k`$; so by (15.10) and (15.12) $`|𝖣|\le\delta`$ and $`|\nabla𝖣|\le\delta`$ with $`\delta=C(m+1)\varepsilon^2`$. Let
```math
p=p_i,\quad p'=p_{i-1},\quad r=|p-p'|,\quad\nabla h_i(p)=M\hat n_i,\quad\nabla h_{i-1}(p')=M'\hat n_{i-1},\qquad M,M'\in[0.48,0.52].
```
The second derivatives of $`h_i`$ and $`h_{i-1}`$ are between $`0.98`$ and $`1.02`$. As $`h_i(p')=𝖤+𝖣(p')`$ and $`h_{i-1}(p)=𝖤-𝖣(p)`$, convexity gives
```math
𝖣(p')\ge M\,\hat n_i\cdot(p'-p)+0.49\,r^2,\qquad-𝖣(p)\ge M'\,\hat n_{i-1}\cdot(p-p')+0.49\,r^2 .
```
We divide the first inequality by $`M`$, the second one by $`M'`$, and add them. As $`0.49/0.52\ge0.94`$, the result is
```math
1.88\,r^2\le|\hat n_i-\hat n_{i-1}|\,r+\frac{𝖣(p')-𝖣(p)}M+𝖣(p)\Big(\frac1M-\frac1{M'}\Big)\le|\hat n_i-\hat n_{i-1}|\,r+2.1\,\delta r+4.4\,\delta\,|M-M'| ,
```
and $`|M-M'|\le|\nabla h_i(p)-\nabla h_{i-1}(p')|\le|\nabla h_i(p)-\nabla h_i(p')|+|\nabla𝖣(p')|\le1.02\,r+\delta`$. So $`r\le|\hat n_i-\hat n_{i-1}|+6\delta`$ (for $`r\ge\delta`$ use $`\delta^2\le\delta r`$). By (D2), and since $`v\mapsto v/|v|`$ is Lipschitz for $`|v|\ge3`$, this is (15.28).

5. *Corrector.* $`\chi_i`$, $`\hat p_i`$ and $`G_i`$ are defined as before, with the new $`p_i`$, $`\mu_i`$ and $`𝖧`$. (15.29) is true, since its proof uses only (15.11), (15.24) and $`\mu_i\ge\frac1{11}`$.

6. *Proof of Lemma 15.2, formula (15.30).* The formula for $`f(p_i)`$ contains $`h_i(p_i)=𝖤`$, and the formula for $`\nabla f(p_i)\cdot\nabla\chi_i`$ contains $`\nabla h_i(p_i)=\mu_iv_i`$. Both identities are exact by 3. The remainder $`O(|\nabla\chi_i|^2)`$ needs only bounded second derivatives. So (15.30) is true.

7. *Proof of Lemma 15.2, slow levels.* At the modes of the four tent harmonics of a slow level $`j`$ we now have $`|p_{i,\nu}|\le\mu_i\beta_{i,j}+C_\lambda\varepsilon`$, and $`|p_{i,\nu}|\le C_\lambda\varepsilon`$ at the weak modes and at the modes $`20`$, $`12`$ (translated by $`44j`$). As $`J_\nu^0\ge\rho\ge\Lambda_*^{-1}`$ at the regular modes and $`J^0_\nu\ge\Lambda_*^{-101}`$ at all modes, (15.7) gives $`|p_{i,\nu}|/J_\nu^0\le C\Lambda_*\omega_f+C_\lambda\Lambda_*^{101}\varepsilon\le\varepsilon^{1/2}`$ for small $`\varepsilon`$. This is the estimate which is used in Part 3. So (15.32) and Lemma 15.2(a) are true.

8. *Lemma 15.2(b).* The first claim is proved as before, and $`|G_i|\le10^{-3}`$ follows from (30.14), (30.15) and (15.29). For the last claim we write
```math
\partial_p𝖧(\hat p_i,x)-\mu_iv_i=\big[\partial_p𝖧(\hat p_i,x)-\partial_p𝖧(p_i,x)\big]+\big[\partial_p𝖧(p_i,x)-\nabla h_i(p_i)\big].
```
The first bracket is at most $`1.01\,|\nabla\chi_i|`$. In the second one $`h^*`$ cancels; it is a sum of terms $`\nabla w_k(p_i)`$ with factors of modulus $`\le2`$, so it is at most $`C(m+1)^{1/2}\varepsilon^2`$. This is the bound of Part 3.

9. *Lemma 15.3, (15.33) to (15.35), Lemma 15.5 and Lemma 15.6(a)* use (15.26), Lemma 15.2, $`\mu_i|v_i|\in[0.499,0.501]`$ and the bounds for the second derivatives of $`𝖧`$. All this is true.

10. *Lemma 15.6(b).* Now $`|x'-p|\le C_\lambda\varepsilon`$ instead of $`\varepsilon^{3/2}`$, and $`|\hat p-\mu_iv_i|\le|\nabla\chi_i|+C_\lambda\varepsilon`$ instead of $`2\varepsilon`$. Both are much smaller than $`\varepsilon^{1/4}`$, and the proof is the same. The bound $`|p'|\le\varepsilon^{3/2}`$ is unchanged.

11. *15.10* uses (15.28), (15.26), (i), (ii), the bound for $`\chi_i`$ in (15.29) and the Lemmas 15.4 to 15.6.

12. *15.11.* As in Part 3 we get (15.41), so the truncation in the functions $`w_k`$ is inactive. On the orbit $`𝖧=𝖤`$, hence $`|p|\le0.51<1`$ by (30.14), and $`\psi(|p|^2)=1`$ near the orbit. So $`(p,x)`$ is a solution of the system with the Hamiltonian (30.12). The component of $`\vartheta`$ in $`𝒩`$ is found by integration, because its derivative is a function of $`J`$ and of the numbers $`k\cdot x`$. As $`𝖧`$ is even in $`\vartheta`$, both directions of time are possible.

*Step 4: conclusion for $`d=1`$, $`𝖦=1`$.* We write $`\varepsilon_1=\varepsilon^2`$ again. By Step 3 there is a solution $`\widehat w(t)`$, $`0\le t\le T=\sigma_1/(|\lambda|\widehat\varepsilon^{\,2})`$, of the system with the Hamiltonian $`\Lambda+Z_4+Z_6+ℳP`$ with $`|\widehat w_\nu|^2=\widehat\varepsilon^{\,2}J_\nu`$. By 15.11 the action $`J_{38}`$ changes by at least $`\frac1{12}`$, $`\sigma_1\le C\varepsilon_1^{-2}\Lambda_*^{267}`$, and the estimate of the weighted norm in 15.11 gives $`|\widehat w(t)|_\omega\le C\widehat\varepsilon\le C\varepsilon`$. Since $`\widehat\varepsilon^{\,2}=\mu_0^{-1/2}\varepsilon^2`$ and $`\Lambda_*\le\Omega(\varepsilon_1)^3`$,
```math
T\le\frac{C\mu_0^{1/2}}{|\lambda|}\,\varepsilon^{-2}\,\varepsilon^{-4}\,\Lambda_*^{267}\le\varepsilon^{-6}\,\Omega(\varepsilon^2)^{804}
```
for small $`\varepsilon`$, and $`|\widehat w_{38}|^2`$ changes by at least $`\frac1{12}\mu_0^{-1/2}\varepsilon^2\ge\varepsilon^2/138`$. Let $`u=\Phi'(\widehat w)`$. As at the end of 15.11 the properties (W1), (W2) of $`\omega`$ give $`|X_{\chi_2}(w)|_\omega\le C|w|_\omega^3`$ and $`|X_{\chi_3}(w)|_\omega\le C|w|_\omega^5`$, so $`|u-\widehat w|_\omega\le C\varepsilon^3`$. So $`u`$ is a solution of the system with the Hamiltonian $`H_\lambda+F`$, $`|u(t)|_\omega\le C\varepsilon`$ for $`0\le t\le T`$, and $`|u_{38}|^2`$ changes by at least $`\varepsilon^2/138-C\varepsilon^4\ge\varepsilon^2/150`$. As in the proof of Corollary 7.1 of Part 3, $`\Omega(\varepsilon^2)`$ is at most $`C(\log\frac1\varepsilon)^{1+s}`$ in the case 1, $`C(\log\frac1\varepsilon)^2\exp(C(\log\frac1\varepsilon)^\beta)`$ in the case 2, and $`C(\log\frac1\varepsilon)^2\varepsilon^{-176a}`$ in the case 3; and $`804\cdot176=141504<142000`$. This gives 1. to 3. for small $`\varepsilon`$.

*Step 5: arbitrary $`d`$ and $`𝖦`$.* As in the proof of Proposition 19.3 let $`F^{(1)}`$ be the function for $`d=1`$ with $`\lambda/g_{11}`$ instead of $`\lambda`$, and let $`F`$ have the coefficients $`g_{11}f^{(1)}`$ if all indices are in $`ℤe_1`$, and $`0`$ otherwise. The functions with $`u_n=0`$ for $`n\notinℤe_1`$ form an invariant space, and there $`u(t)=u^{(1)}(g_{11}t)`$ is a solution if $`u^{(1)}`$ is one in dimension one. So the times $`T`$ are divided by $`g_{11}`$; for small $`\varepsilon`$ this constant is absorbed, because $`804<805`$ and $`141504<142000`$ (in 2. by the constant $`C`$). $`F`$ is in $`𝒫(C_0')`$ and has no terms of degree six. $`\square`$

*Consequence.* Let (DC) hold, and let $`C_0`$ be large. We consider the time up to which **the actions** are stable, in the sense of the second estimate in (26.4), for all $`F\in𝒫(C_0)`$ without terms of degree six and all data with $`\|u(0)\|_s\le K_0\varepsilon`$, $`s\ge s_0`$. By Theorem 11 and Proposition 30.4 (with $`K_0\varepsilon/C`$ instead of $`\varepsilon`$; the constants are absorbed, because $`804<805`$) it lies between $`\varepsilon^{-6}(\log\frac1\varepsilon)^{s/(4d)}`$ and $`\varepsilon^{-6}(\log\frac1\varepsilon)^{805(1+s)}`$, up to a constant. For Gevrey data with $`\beta<1`$ no exponent of $`\log\frac1\varepsilon`$ larger than $`\beta`$ is possible in (a), and for data in a strip no time $`\varepsilon^{-6-\delta}`$, $`\delta>0`$, is possible for all widths $`a>0`$.

*What this does not say.* On the orbits of Proposition 30.4 the norm of the solution remains $`\le C\varepsilon`$. So nothing is said about the time up to which the first estimate in (26.4), $`\|u(t)\|_s\le C\varepsilon`$, is true. For the cubic equation with $`d\ge2`$, and for local equations, on tori with (DC), we do not know an upper bound for the time of stability.

*$`F`$ is not local.* For $`d\ge2`$ this follows from the case $`d=1`$: the coefficients of $`F`$ are $`0`$ if an index is not in $`ℤe_1`$, so a local $`F`$ would be $`0`$; but $`F\ne0`$, because the function $`F^{(1)}`$ for $`d=1`$ is not local. Let $`d=1`$. The resonant part of the terms of degree eight of $`F`$ is $`ℳP-Z_8`$, where $`Z_8`$ is the resonant part of the terms of degree eight in the normal form of the cubic equation, as in Section 31. $`ℳP`$ contains no monomial without a common index $`n_i=m_k`$. $`Z_8`$ contains no such monomial either: (31.2) is true for $`d=1`$ with the same proof, and for the integrals of motion with $`f(n)=n^k`$, $`k=1,2,3,4`$ (Remark 2 in 26.2), it would give $`\{n_i\}=\{m_i\}`$. If $`F`$ were local, its part of degree eight would be $`\mu\int|u|^8`$. The monomial with $`n=(0,4,7,11)`$, $`m=(1,2,9,10)`$ is resonant and has no common index, so $`\mu=0`$. But then $`F`$ has only terms of degree $`\ge10`$, and the actions would be stable up to the time $`c\,\varepsilon^{-8}`$ (see *What is trivial* in 32.2). This contradicts 1. (Instead of the integrals of motion [ZSh] a finite sum is enough here: the paragraph needs only that the octet $`(0,4,7,11;1,2,9,10)`$ has the coefficient $`0`$ in $`Z_8`$, and the third auditor computed this coefficient exactly, from (31.1) and from the iterated brackets.)

### 30.8 The better power of the logarithm in Theorems 8(b) and 8′(b)

**Proposition 30.5.** *(i) Theorem 8(b) is true with the time $`c\,\varepsilon^{-4}(\log\frac1\varepsilon)^{s/(4d)}`$ instead of $`c\,\varepsilon^{-4}(\log\frac1\varepsilon)^\varrho`$.*

*(ii) Under the conditions (A1) and (A2) instead of (DC), i.e. for Theorem 8′(b), the same is true with $`c\,\varepsilon^{-4}(\log\frac1\varepsilon)^{s/(2d(d+1))}`$. (In both cases $`s\ge s_0`$, where $`s_0`$ depends only on $`d`$ and $`\tau`$.)*

*Proof.* We repeat 30.4 one order lower, with the objects of Section 20; in particular $`N`$ and $`𝐁`$ are now those of 20.3.

(i) Let $`M=\frac s4`$, $`\Theta=L^2`$, $`\Theta_h=N^{1/50}`$ and $`T=c_7\eta^{-2}L^M\le\eta^{-2.1}`$. *Step 1* is as in the proof of (b) in 20.6: the left side of (20.23) is at most $`C\big(L^{-\frac s4+2\tau+\frac{3d}4}+L^{-\frac s4+4\tau+\frac{3d}2+\frac12}\big)`$, which tends to $`0`$. *Step 2:* $`W_b`$ commutes with $`\Lambda_N`$ and $`h_0`$ and with the part $`h_1^0(J)`$ of $`h_1`$. So by (20.13), (20.15) and (20.10)
```math
\Big|\frac d{dt}W_b(z(t))\Big|\le\eta^2\,\Big|\sum_{\kappa\inℛ_6}(\kappa\cdot w^b)\,h_1^\kappa(z(t))\Big|+C\,\Theta_h^s\big(\eta^3𝐁^4+\varepsilon^{12}\big),
```
and the last term is at most $`\eta^{2.7}`$. By Lemma 20.6 $`x\le5|q_2|`$, $`x\le256|q_3|^2`$, and the coefficient of $`h_1^\kappa`$ is at most $`C|q_3|^{4\tau}`$. As for (30.8) the first sum is at most $`CL^{-M}`$, because $`s-2M-4\tau>\frac d2`$. So $`W_b`$ grows at most by $`C(c_7+\eta^{0.6})`$. *Step 3:* Lemma 20.4 with $`\Theta_h`$ in the place of $`\Theta`$ has the error $`C\big(\eta+c_7L^M\varepsilon^{\rho/(5s)}+\eta^{0.9}\big)`$, which tends to $`0`$. *Step 4* is the same, with (20.16) instead of (28.3).

(ii) We use 20.8. By Lemma 20.9 $`x\le C|q_3|^{d+1}`$, and the coefficient of $`h_1^\kappa`$ is at most $`C|q_3|^{\sigma_1}`$, $`\sigma_1=2(d+1)\tau`$. Let $`M=\frac s{2(d+1)}`$ and otherwise the same numbers as in (i). In Step 1, with $`S_0=C'L^{-(s-\sigma_1-d/2)/(d+1)}`$ as in 20.8, the left side of (20.23) (with $`\sigma_1`$ instead of $`4\tau`$) is at most
```math
C\Big(L^{-\frac s{2(d+1)}+\frac d2+2\tau+\frac d{2(d+1)}}+L^{-\frac{sd}{2(d+1)}+\frac{3d}2+\sigma_1+\frac12}\Big),
```
which tends to $`0`$ if $`s_0`$ is large enough, depending on $`d`$ and $`\tau`$. In Step 2 $`x^{2s}\le CL^{-M}|q_1|^s|q_2|^s|q_3|^{(d+1)M}`$, and the sum over $`q_3`$ converges, because $`s-(d+1)M-\sigma_1=\frac s2-\sigma_1>\frac d2`$. The rest is as in (i). $`\square`$

(For $`d=1`$ compare Corollary 4.1 of Part 2, which gives the exponent $`s-\frac12`$ for the stability of the actions.) By Proposition 19.3, with the exponent from Corollary 7.1 of Part 3, the actions are in general not stable up to the time $`\varepsilon^{-4}(\log\frac1\varepsilon)^{805(1+s)}`$ if $`C_0`$ is large.

## 31. Proofs of Propositions 26.1, 26.2 and of Corollary 26.3

**Lemma 31.1 (the coefficients of order eight).** *Let (A1) hold and $`F=0`$, and let $`𝐯=v_{n_1}v_{n_2}v_{n_3}v_{n_4}\bar v_{m_1}\bar v_{m_2}\bar v_{m_3}\bar v_{m_4}`$ be a resonant monomial with $`n_i\ne m_k`$ for all $`i,k`$. We consider triples $`E`$ of the eight factors of $`𝐯`$ which contain factors of both kinds, $`v`$ and $`\bar v`$. Let $`x,x'`$ be the indices of the two factors of the same kind in $`E`$ and $`y`$ the index of the third factor, and*
```math
D(E)=\langle𝖦(x-y),x'-y\rangle\ (\ne0).
```
*Then the coefficient of $`𝐯`$ in $`\frac13\{\{H_4,\chi_2\},\chi_2\}+\frac16\{\{Z_4,\chi_2\},\chi_2\}`$, where $`\chi_2`$ is as in Section 27 and $`Z_4=\lambdaℳ^2-\frac\lambda2\sum|v_n|^4`$ is the part of $`H_4`$ with the trivial quadruples, is*
```math
\frac{2\lambda^3}{\nu}\sum_{\{E,E'\}}\frac1{D(E)\,D(E')} .\qquad(31.1)
```
*The sum is over all unordered pairs of disjoint triples, and $`\nu`$ is the number of permutations of the eight factors which leave all indices and the kinds unchanged.*

*Proof.* Let $`\mu=\frac\lambda2`$. The functions $`H_4`$, $`\chi_2`$ and $`Z_4`$ are sums over ordered quadruples $`V`$ with the coefficients $`\mu`$; $`\frac{i\mu}{\Omega(V)}`$ or $`0`$, if $`V`$ is non-trivial or trivial; and $`0`$ or $`\mu`$, if $`V`$ is non-trivial or trivial. By (A1) $`\Omega(V)\ne0`$ for all non-trivial $`V`$. The bracket
```math
\{X,Y\}=-i\sum_l\big(\partial_{v_l}X\,\partial_{\bar v_l}Y-\partial_{\bar v_l}X\,\partial_{v_l}Y\big)
```
contracts a factor $`v_l`$ of $`X`$ with a factor $`\bar v_l`$ of $`Y`$, with the number $`-i`$, or a factor $`\bar v_l`$ of $`X`$ with a factor $`v_l`$ of $`Y`$, with the number $`i`$. So a term of $`\{\{X,Y\},Z\}`$ belongs to a chain of three quadruples: a middle one $`M`$, which is contracted with the two others, and two ends $`E,E'`$. $`Z`$ is an end, because $`X`$ and $`Y`$ are contracted with each other. An end contains three factors of $`𝐯`$, of both kinds, and a factor with an inner index $`l`$; $`M`$ contains the other two factors of $`𝐯`$. As $`𝐯`$ has no common index, the ends are non-trivial. We write $`E`$ also for the triple of factors of $`𝐯`$ in the end $`E`$. The triples $`E,E'`$ determine the inner indices and the chain, up to the order of the factors in the quadruples. (A chain consists of three ordered quadruples together with the two pairs of factors which are contracted. So the four orders below give four different terms, also if the two inner indices or the two ends are equal, and every term which belongs to $`𝐯`$ is obtained exactly once.)

*The contribution of one chain.* Let $`\sigma(E)=1`$ if the triple $`E`$ has two factors $`v`$; then its fourth factor is $`\bar v_l`$, and $`M`$ contains $`v_l`$. Let $`\sigma(E)=-1`$ if $`E`$ has two factors $`\bar v`$. The orders $`(X,Y,Z)=(M,E,E')`$ and $`(M,E',E)`$ give the number $`(-i\sigma(E))(-i\sigma(E'))=-\sigma(E)\sigma(E')`$, and the orders $`(E,M,E')`$ and $`(E',M,E)`$ give $`\sigma(E)\sigma(E')`$, because $`\{E,M\}=-\{M,E\}`$. If $`M`$ is non-trivial, the chain contributes only to the first iterated bracket, namely
```math
\tfrac13\,\sigma(E)\sigma(E')\,\mu^3\Big(-2\,\frac{i}{\Omega_E}\frac{i}{\Omega_{E'}}+\frac i{\Omega_M}\frac i{\Omega_{E'}}+\frac i{\Omega_M}\frac i{\Omega_E}\Big)=\tfrac13\,\sigma(E)\sigma(E')\,\frac{\mu^3}{\Omega_E\Omega_{E'}}\Big(2-\frac{\Omega_E+\Omega_{E'}}{\Omega_M}\Big).
```
In the sum $`\Omega_E+\Omega_M+\Omega_{E'}`$ the inner indices cancel, so it is the number $`\Omega`$ of $`𝐯`$, which is $`0`$. So the last factor is $`3`$. If $`M`$ is trivial, the first iterated bracket gives $`\frac13\sigma(E)\sigma(E')\mu^3\cdot\frac2{\Omega_E\Omega_{E'}}`$, and the second one, where only $`X=M`$ is possible, gives $`\frac16\sigma(E)\sigma(E')\mu^3\cdot\frac2{\Omega_E\Omega_{E'}}`$. So in all cases the contribution is
```math
\mu^3\,\frac{\sigma(E)}{\Omega_E}\,\frac{\sigma(E')}{\Omega_{E'}}=\frac{\mu^3}{4\,D(E)\,D(E')} .
```
For the last equation we use (27.3). If $`\sigma(E)=1`$, then $`\Omega_E=\Omega(x,x';y,l)=-2D(E)`$. If $`\sigma(E)=-1`$, then $`\Omega_E=\Omega(y,l;x,x')=-\Omega(x,x';y,l)=2D(E)`$.

*The number of chains.* Let a pair $`\{E,E'\}`$ of disjoint triples of factors of $`𝐯`$ be given. In each of the three quadruples the two factors $`v`$ and the two factors $`\bar v`$ can be interchanged. This gives $`4^3`$ chains of ordered quadruples. (The positions of the contracted factors belong to the chain. So this is right also if an inner index is equal to an outer one, or if $`E`$ and $`E'`$ have the same indices.) The outer factors of a chain which belongs to $`𝐯`$ can be identified with the eight factors of $`𝐯`$ in $`\nu`$ ways; so, if we take all pairs $`\{E,E'\}`$, we get every chain exactly $`\nu`$ times. Hence the coefficient is $`\frac{64}\nu\cdot\frac{\mu^3}4\sum\frac1{D(E)D(E')}`$, and this is (31.1). $`\square`$

*Remark.* Each pair $`\{E,E'\}`$ is a tree of three interactions, with $`M`$ in the middle. Sums over trees of this kind are standard: see the diagram technique in [ZS, Section 2], and [JM, Section 1] for normal forms in dimension one.

**Lemma 31.2 (the octets).** *Let $`d\ge2`$, let (A1) hold and $`F=0`$. Let $`o\inℤ^d`$, let $`p,q\inℤ^d`$ be linearly independent, and*
```math
n=(o,\ o+2q,\ o+p+q,\ o+p+q),\qquad m=(o+q,\ o+q,\ o+p,\ o+p+2q).
```
*The monomial $`𝐯`$ with these indices is resonant, no $`n_i`$ is an $`m_k`$, and its coefficient in the function of Lemma 31.1 is*
```math
8\lambda^3\,\frac{(AC-B^2)^2\,(AC+B^2)}{A\,B^2\,C\,(A^2-4B^2)\,(B^2-4C^2)}\ \ne\ 0,\qquad A=\langle𝖦p,p\rangle,\quad B=\langle𝖦p,q\rangle,\quad C=\langle𝖦q,q\rangle.
```

*Proof.* For $`o=0`$ both sums are $`2p+4q`$, and $`\sum n_i\otimes n_i=\sum m_i\otimes m_i=2p\otimes p+6q\otimes q+2(p\otimes q+q\otimes p)`$. A translation by $`o`$ preserves both equalities. So $`𝐯`$ is resonant, for every $`𝖦`$. As $`p,q`$ are linearly independent, no $`n_i`$ is an $`m_k`$. Here $`\nu=2!\,2!=4`$, because $`n_3=n_4`$ and $`m_1=m_2`$.

*The numbers $`D(E)`$.* For a triple with two factors $`v`$, with the indices $`n_i,n_j`$, and the third index $`m_k`$ they are

| | $`m_1`$ and $`m_2`$ | $`m_3`$ | $`m_4`$ |
|---|---|---|---|
| $`n_1,n_2`$ | $`-C`$ | $`A-2B`$ | $`A+2B`$ |
| $`n_3,n_4`$ | $`A`$ | $`C`$ | $`C`$ |
| $`n_1,n_3`$ and $`n_1,n_4`$ | $`-B`$ | $`-B`$ | $`B+2C`$ |
| $`n_2,n_3`$ and $`n_2,n_4`$ | $`B`$ | $`2C-B`$ | $`B`$ |

and for a triple with the indices $`m_j,m_k`$ and the third index $`n_i`$

| | $`n_1`$ | $`n_2`$ | $`n_3`$ and $`n_4`$ |
|---|---|---|---|
| $`m_1,m_2`$ | $`C`$ | $`C`$ | $`A`$ |
| $`m_3,m_4`$ | $`A+2B`$ | $`A-2B`$ | $`-C`$ |
| $`m_1,m_3`$ and $`m_2,m_3`$ | $`B`$ | $`2C-B`$ | $`B`$ |
| $`m_1,m_4`$ and $`m_2,m_4`$ | $`B+2C`$ | $`-B`$ | $`-B`$ |

(For instance, for $`n_1,n_2`$ and $`m_3`$: $`\langle𝖦(-p),2q-p\rangle=A-2B`$.) By (A1) all these numbers are different from $`0`$, since they are $`\pm\langle𝖦\xi,\xi'\rangle`$ with $`\xi\in\{p,q\}`$ and $`\xi'\in\{p,q,p\pm2q\}`$. Let
```math
U=A^2-4B^2,\quad W=4C^2-B^2;\qquad\frac1{A-2B}+\frac1{A+2B}=\frac{2A}U,\quad\frac1{A+2B}-\frac1{A-2B}=-\frac{4B}U,
```
```math
\frac1{2C-B}+\frac1{2C+B}=\frac{4C}W,\qquad\frac1{2C+B}-\frac1{2C-B}=-\frac{2B}W .
```

*Pairs of triples with two factors $`v`$ each.* They consist of $`(n_i,n_j;m_k)`$ and $`(n_{i'},n_{j'};m_{k'})`$, where $`\{i,j\},\{i',j'\}`$ are complementary and $`k\ne k'`$. The sum over $`k\ne k'`$ of a product is the product of the sums minus the sum of the products with $`k=k'`$. For $`\{1,2\},\{3,4\}`$ this is
```math
\Big(-\frac2C+\frac{2A}U\Big)\Big(\frac2A+\frac2C\Big)-\Big(-\frac2{AC}+\frac{2A}{CU}\Big)=-\frac2{AC}-\frac4{C^2}+\frac4U+\frac{2A}{CU},
```
and for $`\{1,3\},\{2,4\}`$ and for $`\{1,4\},\{2,3\}`$ it is
```math
\Big(-\frac3B+\frac1{B+2C}\Big)\Big(\frac3B+\frac1{2C-B}\Big)-\Big(-\frac2{B^2}-\frac2W\Big)=-\frac9{B^2}-\frac5W+\frac2{B^2}+\frac2W=-\frac7{B^2}-\frac3W .
```
So the sum over these pairs is
```math
S_1=-\frac2{AC}-\frac4{C^2}+\frac4U+\frac{2A}{CU}-\frac{14}{B^2}-\frac6W .
```

*Pairs of triples with two factors $`\bar v`$ each.* If we exchange the $`n_i`$ and the $`m_k`$, we get the octet which belongs to $`o+p,\,-p,\,q`$. So the second table arises from the first one if $`n_1,n_2,n_3,n_4,m_1,m_2,m_3,m_4`$ are replaced by $`m_3,m_4,m_1,m_2,n_3,n_4,n_1,n_2`$ and $`B`$ by $`-B`$. As $`S_1`$ is an even function of $`B`$, the sum is $`S_1`$ again.

*Mixed pairs.* They consist of $`(n_i,n_j;m_k)`$ and $`(n_{i'};m_{j'},m_{k'})`$ with $`i'\ne i,j`$ and $`j',k'\ne k`$. For given $`i'`$ and $`k`$ let $`t(i',k)`$ be the sum of the three numbers $`1/D`$ which belong to $`n_{i'}`$ and the pairs of indices $`m_{j'},m_{k'}`$ with $`j',k'\ne k`$. By the second table

| $`t(i',k)`$ | $`k=1`$ and $`k=2`$ | $`k=3`$ | $`k=4`$ |
|---|---|---|---|
| $`i'=1`$ | $`\frac1B+\frac1{B+2C}+\frac1{A+2B}`$ | $`\frac1C+\frac2{B+2C}`$ | $`\frac1C+\frac2B`$ |
| $`i'=2`$ | $`-\frac1B+\frac1{2C-B}+\frac1{A-2B}`$ | $`\frac1C-\frac2B`$ | $`\frac1C+\frac2{2C-B}`$ |
| $`i'=3`$ and $`i'=4`$ | $`-\frac1C`$ | $`\frac1A-\frac2B`$ | $`\frac1A+\frac2B`$ |

We multiply $`1/D(n_i,n_j;m_k)`$ by the sum of $`t(i',k)`$ over the two $`i'\ne i,j`$ and sum over $`k`$.

* $`\{i,j\}=\{1,2\}`$: $`\ 2\Big[\frac2{C^2}+\frac1{A-2B}\big(\frac1A-\frac2B\big)+\frac1{A+2B}\big(\frac1A+\frac2B\big)\Big]=\frac4{C^2}+2\Big[\frac2U-\frac8U\Big]=\frac4{C^2}-\frac{12}U`$.
* $`\{i,j\}=\{3,4\}`$: $`\ \frac2A\Big[\frac{4C}W+\frac{2A}U\Big]+\frac1C\Big[\frac4C+\frac{8C}W\Big]=\frac{8C}{AW}+\frac4U+\frac4{C^2}+\frac8W`$.
* $`\{i,j\}=\{1,3\}`$ and $`\{2,4\}`$ together. $`k=1,2`$: here $`1/D=\mp\frac1B`$, the numbers $`t(3,k)`$ and $`t(4,k)`$ cancel, and we get $`\frac2B\big[t(1,1)-t(2,1)\big]=\frac2B\big[\frac2B-\frac{2B}W-\frac{4B}U\big]=\frac4{B^2}-\frac4W-\frac8U`$. $`k=3,4`$:
```math
-\frac1B\Big(\frac1A+\frac1C-\frac4B\Big)+\frac1B\Big(\frac1A+\frac1C+\frac4B\Big)+\frac1{2C-B}\Big(\frac1A+\frac1C+\frac2{B+2C}-\frac2B\Big)+\frac1{B+2C}\Big(\frac1A+\frac1C+\frac2{2C-B}+\frac2B\Big)
```
```math
=\frac8{B^2}+\Big(\frac1A+\frac1C\Big)\frac{4C}W+\frac4W-\frac4W=\frac8{B^2}+\frac{4C}{AW}+\frac4W .
```
The sum is $`\frac{12}{B^2}-\frac8U+\frac{4C}{AW}`$. The pairs $`\{1,4\}`$ and $`\{2,3\}`$ give the same.

So the sum over the mixed pairs is
```math
S_2=\frac8{C^2}+\frac{24}{B^2}-\frac{24}U+\frac{16C}{AW}+\frac8W .
```

*The result.* We have
```math
2S_1+S_2=-\frac4{AC}-\frac4{B^2}+\frac{4(A-4C)}{CU}-\frac{4(A-4C)}{AW}.
```
Since $`AW-CU=4AC^2-AB^2-A^2C+4B^2C=-(A-4C)(AC+B^2)`$, this is
```math
-\frac{4(AC+B^2)}{AC}\Big[\frac1{B^2}+\frac{(A-4C)^2}{UW}\Big]=-\frac{4(AC+B^2)}{AC}\cdot\frac{UW+B^2(A-4C)^2}{B^2\,UW}=-\frac{16\,(AC+B^2)(AC-B^2)^2}{A\,B^2\,C\,U\,W},
```
because $`UW+B^2(A-4C)^2=4A^2C^2-8AB^2C+4B^4`$. By (31.1) the coefficient is $`\frac{2\lambda^3}4`$ times this number, which is the claim. It is different from $`0`$, since $`AC-B^2>0`$. $`\square`$

**Proof of Proposition 26.1(i).** The monomial is that of Lemma 31.2 for $`o=0`$, $`p=e_1`$, $`q=e_2`$. Let $`N\ge10`$. By Lemma 28.1(ii) with $`F=0`$ its coefficient in $`h_2`$ is its coefficient in $`\frac13\{\{H_4,\chi_2\},\chi_2\}+\frac16\{\{h_0,\chi_2\},\chi_2\}`$, where all indices are in $`B_N`$. The inner indices which occur have modulus $`\le3\sqrt5<N`$, so the restriction to $`B_N`$ plays no role, and Lemma 31.2 gives the claim. $`\square`$

The formula was found with a computer algebra system (`formula8.py`), and it was confirmed by a second program, by interpolation (`p5v2_grid.py`: the difference of the coefficient, computed from the iterated brackets, and of the formula, multiplied by the squares of the $`16`$ linear forms which occur as divisors, is a homogeneous polynomial of degree $`30`$, and it vanishes for $`g_{22}=1`$ at all points of a grid of $`31\times31`$ rational points, so it is $`0`$). For example it is $`\frac{10}{357}\lambda^3`$ for $`𝖦=\begin{pmatrix}1&\sqrt2\\\sqrt2&3\end{pmatrix}`$. The proof above does not use these programs. Lemma 31.1 was compared with the iterated brackets for $`95`$ random octets in $`d=1,2,3`$ (`check_lemma311.py`; for $`d=1`$ all these coefficients are $`0`$, in accordance with the integrability), and the tables and sums in the proof of Lemma 31.2 were checked by `check_chains.py`.

**Proof of Proposition 26.1(ii).** Let $`𝖦=\begin{pmatrix}1&\sqrt2\\\sqrt2&3\end{pmatrix}`$; the determinant is $`1`$. Suppose that $`\langle𝖦p,q\rangle=p_1q_1+3p_2q_2+\sqrt2(p_1q_2+p_2q_1)=0`$ for $`p,q\inℤ^2\setminus\{0\}`$. Then $`p_1q_1+3p_2q_2=0`$ and $`p_1q_2+p_2q_1=0`$. If $`p_2=0`$ or $`p_1=0`$, then $`q=0`$. If $`p_1p_2\ne0`$, then $`q_1=-p_1q_2/p_2`$ and $`q_2(3p_2^2-p_1^2)=0`$, so $`q_2=0`$, because $`3`$ is not the square of a rational number, and $`q_1=0`$. So (A1) holds. The number $`\mathrm{tr}(𝖦S)=(S_{11}+3S_{22})+2\sqrt2\,S_{12}`$ is in $`ℤ[\sqrt2]`$; if it is not $`0`$, the product with its conjugate is a non-zero integer, and so $`|\mathrm{tr}(𝖦S)|\ge c/|S|`$. This is (A2). For $`S=\mathrm{diag}(-3,1)`$ the trace is $`0`$, so (DC) is false.

Let $`n=((0,-1),(0,0),(0,1))`$ and $`m=((-2,0),(1,0),(1,0))`$. Both sums are $`0`$, and $`\sum\omega_{n_i}=3+0+3=6=4+1+1=\sum\omega_{m_k}`$. So the monomial is resonant, with $`S=\mathrm{diag}(-6,2)\ne0`$. No $`n_i`$ is an $`m_k`$, so by (A1) all the quadruples $`V_1,V_2`$ in (27.4) are non-trivial, and as in the proof of Proposition 27.2 the coefficient of the monomial in $`h_1`$ (for $`N\ge10`$) is the sum over the $`6\cdot3=18`$ different ordered sextuples which give it, that is
```math
18\cdot\Big(-\frac{\lambda^2}{18}\sum_{c,k}\frac1{D_{c,k}}\Big)=-\lambda^2\sum_{c,k}\frac1{D_{c,k}},\qquad D_{c,k}=\langle𝖦(n_i-m_k),n_j-m_k\rangle .
```
(The coefficient $`-\lambda^2/(2D)`$ for one ordered sextuple has to be averaged over the $`36`$ permutations, and each of the nine numbers $`D_{c,k}`$ occurs in $`4`$ of them.) For $`m_k=(-2,0)`$ the vectors $`n_i-m_k`$ are $`(2,-1),(2,0),(2,1)`$, and the three numbers $`D`$ are $`4-2\sqrt2`$, $`4+2\sqrt2`$ and $`1`$. The sum of the inverses is $`\frac8{16-8}+1=2`$. For each of the two indices $`m_k=(1,0)`$ the vectors are $`(-1,-1),(-1,0),(-1,1)`$, the numbers $`D`$ are $`1+\sqrt2`$, $`1-\sqrt2`$ and $`-2`$, and the sum of the inverses is $`-2-\frac12=-\frac52`$. So $`\sum1/D_{c,k}=2-5=-3`$, and the coefficient is $`3\lambda^2`$. $`\square`$

*Remark.* For this torus the exponent $`4`$ in the trivial time cannot be raised by the argument of this part. Theorem 8′ applies to it.

**Proof of Proposition 26.2(i).** *Notation.* In this proof the index of a formal sum is its degree. All formal sums consist of monomials $`𝐯=v_{n_1}\cdots v_{n_j}\bar v_{m_1}\cdots\bar v_{m_j}`$ with $`\sum n_i=\sum m_i`$; the monomial is resonant if $`\sum\omega_{n_i}=\sum\omega_{m_i}`$. If $`\chi`$ has degree $`2j\ge4`$, then $`e^{\mathrm{ad}\,\chi}G=\sum_k\frac1{k!}\{\dots\{\{G,\chi\},\chi\}\dots,\chi\}`$ is well defined for formal series $`G`$, since the bracket with $`\chi`$ raises the degree by $`2j-2\ge2`$. It is invertible, and it respects brackets by the Jacobi identity. (Each coefficient of an iterated bracket is a finite sum, so identities for polynomials in finitely many variables carry over to formal sums.) The same is true for the composition
```math
𝒯=\cdots\, e^{\mathrm{ad}\,\chi_8}\,e^{\mathrm{ad}\,\chi_6}\,e^{\mathrm{ad}\,\chi_4}
```
of infinitely many such maps with $`\chi_4,\chi_6,\chi_8,\dots`$ of the degrees $`4,6,8,\dots`$, because only finitely many of them have an influence on the terms of a given degree.

*The normal form.* As in Lemma 28.1 we choose successively $`\chi_4,\chi_6,\dots`$ such that
```math
𝒯H=\Lambda+Z_4+Z_6+Z_8+\dots,
```
where all monomials of the $`Z_{2j}`$ are resonant: $`\chi_{2j}`$ has the coefficients $`ic/\Omega`$ on the non-resonant monomials of degree $`2j`$ with coefficient $`c`$ in the previous Hamiltonian, where $`\Omega=\sum\omega_{n_i}-\sum\omega_{m_i}\ne0`$. No lower bound for $`|\Omega|`$ is needed, since all sums are formal. By (A1) the resonant quadruples are the trivial ones, so $`Z_4=\lambdaℳ^2-\frac\lambda2\sum|v_n|^4`$ is a function of the actions. The terms of degree eight before the step with $`\chi_8`$ are
```math
\tfrac12\{\{H_4,\chi_4\},\chi_4\}+\tfrac16\{\{Z_4-H_4,\chi_4\},\chi_4\}+\{Z_4,\chi_6\},
```
because $`\{\Lambda,\chi_4\}=Z_4-H_4`$. The last bracket has no resonant monomials. So $`Z_8`$ is the resonant part of $`\frac13\{\{H_4,\chi_4\},\chi_4\}+\frac16\{\{Z_4,\chi_4\},\chi_4\}`$, as in Lemma 28.1(ii), and $`\chi_4`$ is the function $`\chi_2`$ of Section 27.

*Comparison of the degrees.* Let $`Y`$ be as in (i) and $`𝒯Y=Y_2+Y_4'+Y_6'+Y_8'+\dots`$ with $`Y_2=\sum f(n)|v_n|^2`$. The series $`\{Y,H\}`$ has no terms of degree $`\le8`$ (in degree two it is $`\{Y_2,\Lambda\}=0`$), and so $`\{𝒯Y,𝒯H\}=𝒯\{Y,H\}`$ has no terms of degree $`\le8`$. We use three facts: functions of the actions commute; a bracket $`\{P,\Lambda\}`$ contains no resonant monomials, and it is $`0`$ only if all monomials of $`P`$ are resonant; and
```math
\{Y_2,𝐯\}=i\Big(\sum f(n_i)-\sum f(m_i)\Big)𝐯 .
```

* *Degree $`4`$:* $`\{Y_2,Z_4\}+\{Y_4',\Lambda\}=0`$, so $`\{Y_4',\Lambda\}=0`$. All monomials of $`Y_4'`$ are resonant, and by (A1) $`Y_4'`$ is a function of the actions.
* *Degree $`6`$:* $`\{Y_2,Z_6\}+\{Y_4',Z_4\}+\{Y_6',\Lambda\}=0`$. The second term is $`0`$. The first one contains only resonant monomials and the third one only non-resonant ones, so both are $`0`$. In particular all monomials of $`Y_6'`$ are resonant.
* *Degree $`8`$:* $`\{Y_2,Z_8\}+\{Y_4',Z_6\}+\{Y_6',Z_4\}+\{Y_8',\Lambda\}=0`$.

Let $`𝐯`$ be a resonant monomial of degree eight without a common index $`n_i=m_k`$. It does not occur in $`\{Y_8',\Lambda\}`$. It does not occur in $`\{Y_4',Z_6\}`$ and $`\{Y_6',Z_4\}`$: here one of the two factors is a function of the actions of degree four, so the bracket is a sum of monomials of degree six multiplied by factors $`|v_l|^2`$. So the coefficient of $`𝐯`$ in $`\{Y_2,Z_8\}`$ is $`0`$, that is
```math
\sum_{i=1}^4f(n_i)=\sum_{i=1}^4f(m_i)\qquad\text{if the resonant monomial }𝐯\text{ has no common index and a coefficient }\ne0\text{ in }Z_8.\qquad(31.2)
```

By Lemmas 31.1 and 31.2 this can be applied to the octets
```math
n=(o,\ o+2q,\ o+p+q,\ o+p+q),\qquad m=(o+q,\ o+q,\ o+p,\ o+p+2q)
```
for all $`o\inℤ^d`$ and all linearly independent $`p,q\inℤ^d`$.

*The functional equation.* Let $`\Delta_q(b)=f(b+q)-2f(b)+f(b-q)`$. With $`b=o+q`$ (31.2) says
```math
\Delta_q(b)=\Delta_q(b+p)\qquad(31.3)
```
for all $`b`$ and all linearly independent $`p,q`$. If $`p,q\ne0`$ are linearly dependent, we choose $`r\inℤ^d`$ which is not parallel to $`q`$; then $`p-r`$ is not parallel to $`q`$ either, and (31.3) for $`r`$ and for $`p-r`$ gives (31.3) for $`p`$. So $`\Delta_q(b)=\Delta_q(0)`$ for all $`b,q\inℤ^d`$. We may assume $`f(0)=0`$. Let $`f=f_e+f_o`$ be the decomposition into the even and the odd part. If we add the equations for $`b`$ and $`-b`$, or subtract them, we get
```math
f_e(b+q)+f_e(b-q)=2f_e(b)+2f_e(q),\qquad f_o(b+q)+f_o(b-q)=2f_o(b).
```
The first equation is the parallelogram identity. By the theorem of Jordan and von Neumann, whose proof is algebraic and is valid for complex functions on $`ℤ^d`$, $`𝖡(x,y)=\frac12\big(f_e(x+y)-f_e(x)-f_e(y)\big)`$ is additive in $`x`$ and in $`y`$, and $`f_e(n)=𝖡(n,n)`$. (If one adds the identities for the pairs $`(b,q)=(x+y,z)`$, $`(x+z,y)`$, $`(y+z,x)`$ and uses those for $`(x,y-z)`$, $`(y,x-z)`$, $`(z,x-y)`$ and for $`(x,y)`$, $`(x,z)`$, $`(y,z)`$, one gets $`f_e(x+y+z)=f_e(x+y)+f_e(x+z)+f_e(y+z)-f_e(x)-f_e(y)-f_e(z)`$; this is the additivity.) The second equation gives $`f_o(2b)=2f_o(b)`$ (take $`q=b`$) and then, for $`b=x+y`$ and $`q=x-y`$, $`2f_o(x+y)=f_o(2x)+f_o(2y)=2f_o(x)+2f_o(y)`$; so $`f_o`$ is additive. This is (26.7). $`\square`$

**Proof of Proposition 26.2(ii).** All monomials of $`𝒯H`$ are resonant, and by (DC) they satisfy $`\sum n_i\otimes n_i=\sum m_i\otimes m_i`$. With (26.7) we get $`\sum f(n_i)=\sum f(m_i)`$. So $`\{Y_2,𝒯H\}=0`$ for $`Y_2=\sum f(n)|v_n|^2`$, and $`Y=𝒯^{-1}Y_2`$ satisfies $`\{Y,H\}=𝒯^{-1}\{Y_2,𝒯H\}=0`$. $`\square`$

**Proof of Corollary 26.3.** Suppose that $`Y`$ is such a function. We may assume that $`Y`$ is given by its Taylor series $`Y=\sum_kY_k`$ in the ball $`\|u\|_s<r_1`$, where $`Y_k`$ is a continuous homogeneous polynomial of degree $`k`$, $`Y_0=Y_1=0`$ and $`Y_2=|u_{n_0}|^2`$.

*A formal integral.* For $`\theta\in𝕋^d`$ and $`\beta\in𝕋`$ let $`(T_{\theta,\beta}u)_n=e^{i(n\cdot\theta+\beta)}u_n`$. These maps are isometries of $`H^s`$. They map solutions to solutions, and trigonometric polynomials to trigonometric polynomials. So the mean value $`\bar Y(u)=\int Y(T_{\theta,\beta}u)\,d\theta\,d\beta`$ (with respect to the normalized measure) is a real analytic function with $`\bar Y_2=|u_{n_0}|^2`$, which is constant along the same solutions and invariant under all $`T_{\theta,\beta}`$. By the invariance $`\bar Y_k`$ contains only monomials with $`\sum n_i=\sum m_i`$ and with equal numbers of factors $`u`$ and $`\bar u`$. So $`\bar Y=\bar Y_2+\bar Y_4+\bar Y_6+\dots`$, and each $`\bar Y_{2j}`$ is a formal sum as in Proposition 26.2. Let $`v`$ be a trigonometric polynomial with $`\|v\|_s<r_1`$. The solution with $`u(0)=v`$ is differentiable in $`t`$ with values in $`H^s`$ (it is continuous with values in $`H^{s+2}`$), and $`\dot u(0)`$ is a trigonometric polynomial, too. So $`0=\frac d{dt}\bar Y(u(t))|_{t=0}=\{\bar Y,H\}(v)`$, where in each degree all sums are finite. We replace $`v`$ by $`rv`$, $`0<r\le1`$, and compare the powers of $`r`$; the result is $`\{\bar Y_{2j},\Lambda\}(v)+\{\bar Y_{2j-2},H_4\}(v)=0`$ for every $`j\ge2`$ and all trigonometric polynomials $`v`$. So
```math
\{\bar Y,H\}=0,\qquad\bar Y=|v_{n_0}|^2+\bar Y_4+\bar Y_6+\dots,
```
as an identity between formal sums. So far $`𝖦`$ is arbitrary.

*If (A1) holds,* then by Proposition 26.2(i) the function $`f(n)=\delta_{n,n_0}`$ is a polynomial of degree $`\le2`$. This is false, because a polynomial of one variable $`k`$ which vanishes at all integers $`k\ne0`$ vanishes at $`k=0`$ (consider $`f(n_0+ke_1)`$).

*If (A1) does not hold,* then $`\langle𝖦p,q\rangle=0`$ for some $`p,q\inℤ^d\setminus\{0\}`$. As $`𝖦`$ is positive definite, $`p\ne\pm q`$, so the four indices $`n_0,\ n_0+p+q,\ n_0+p,\ n_0+q`$ are different. The monomial $`𝐯=v_{n_0}v_{n_0+p+q}\bar v_{n_0+p}\bar v_{n_0+q}`$ is resonant, because its number $`\Omega`$ is $`2\langle𝖦p,q\rangle=0`$. In degree four we have $`\{\bar Y_2,H_4\}+\{\bar Y_4,\Lambda\}=0`$. The monomial $`𝐯`$ does not occur in the second bracket. In $`H_4`$ it has the coefficient $`4\cdot\frac\lambda2=2\lambda`$, and $`\{|v_{n_0}|^2,𝐯\}=i𝐯`$, so its coefficient in the first bracket is $`2i\lambda\ne0`$. This is a contradiction. $`\square`$

---

The text goes on in [`NOTE-PART-5.md`](NOTE-PART-5.md) with Section 32.
