*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of Part 9 of the note (now `NOTE-PART-9.md`), Sections 49 and 50 and the subsections 51.5 to 51.7, and 51.3 as second reader. Remarks R1, R2 and R4 are carried out in the published version of the note; the script `check9.py` (R3) is published in the folder `checks/part-9`. sha256 of the original report: 3d602b2ff181f186f7898f9973f6c4146c26f37558b33ce6e01a7f6c66dd5670.*

# Audit of Part 9 (KdV), auditor 2

**Part:** Sections 49 and 50, subsections 51.5 to 51.7; 51.3 as second reader. The rest was read once.

**Object:** the audited version of Part 9 of the note, 37941 bytes, sha256 `b40372fbfef4964c89dc1f56cc55134a3335051adf177f20c27e223b7353d1c8`; the proposed text for the problem sheet, 1578 bytes, sha256 `9f769ebfecedd4ff26a66b7ce3eb2aee734598a56d5602e8ecbe62c534808dd6`.

**Date:** 31 December 2026. The auditor is an AI agent. I looked at no report of another reader.

**Taken as given:** the numbered statements of Part 8 (the audited version with the author's list of corrections) and of Part 6. Every "as in 35.3, 43.3, 44.5, 45.3, 45.5, 45.6" in my part was compared with the original argument.

## 1. Verdict

| Statement | Verdict |
|---|---|
| 49.1: (N1), (N2), (N3) | VALID |
| 49.2: (49.3), (43.6) with the new vectors, invariance of $`h_E`$ | VALID |
| Lemma 49.1 | VALID |
| Proposition 50.1, estimate (50.1) | VALID |
| Proposition 50.1, (44.26) with an absolute constant | VALID |
| 51.3 (second reader): (A1), (A2'), (A3'), (A4') | VALID |
| 51.5: statement (iii) of Theorem 17 | VALID |
| 51.6: convergence of the initial values in (i) of Theorem 17 | VALID |
| 51.7: list of open points, claims, delicate steps | VALID |
| **My part as a whole** | **VALID** |

I found no error and no gap. Nothing has to be corrected. Section 2 contains four optional remarks.

The most critical step is Step 6 of Proposition 50.1. I derived it a second time without the inverse function $`\psi`$ (Section 4). The formulas behind it were tested against a formula for the cubic part of $`V_3`$ which I derived by hand (Section 5), and numerically (Section 6).

*General points.*

* *Order of the constants.* $`j_1`$ is an absolute number. $`\kappa_1`$ is absolute and does not depend on $`j_1`$. $`C_1`$ depends on $`j_1`$, through the factor $`1/\rho_{j_1}`$ of Step 5. $`\kappa_*`$ depends on $`C_1`$, and $`\varepsilon_0`$ on $`\kappa`$. Step 5 uses $`j_1`$ before it is chosen, but it says so, and the choice in Step 6 does not use Step 5. There is no circle.
* *Hidden assumptions.* I found none. No genericity is used, and the smallness of $`\kappa`$ and $`\varepsilon`$ is stated where it is used.
* *Strength of the statements.* I found no sentence in my part which says more than what is proved. The three limits which the text must state ($`F`$ is constructed and not local; Kuksin's Problems 7.5 and 7.6 are not decided; nothing for data bounded in a space of analytic functions) are on the first page, in Section 47 (comments 3 and 4) and in 51.7.

## 2. Remarks (all optional)

* **R1 (51.6, the vector $`e`$).** "The unit vector $`e`$ with $`e\cdot\omega=|\omega|_{𝖼*}`$" is correct, but the norm is not named. Proposal: "is replaced by the vector $`e`$ with $`e_k=𝖼_k^{-1}\omega_k/|\omega|_{𝖼*}`$; it satisfies $`|e|_{𝖼}=1`$ and $`e\cdot\omega=|\omega|_{𝖼*}`$."
* **R2 (proof of Lemma 49.1).** The bound for $`|𝖷_{𝖯}(v)|_p`$ uses that only the terms $`j=j(n)`$ and $`j=j(n)-1`$ of (49.4) contain the mode $`n`$. One could say this before "So".
* **R3 (51.7, "Claims").** The script `check9.py` is mentioned, but it is not in the folder which I got. If the text is published, the script should be published with it, or the sentence should be deleted.
* **R4 (51.7, "Not settled").** The list is complete for what the text claims. One could add the question of comment 4 in Section 47: whether a time $`\varepsilon^{-1}(\log\frac1\varepsilon)^C`$ is possible for solutions which are bounded in every $`H^p`$.

## 3. The delicate points

### (a) 49.1

*Comparison with Part 8.* $`\lambda_j<12`$ holds exactly for $`j\le4094`$. So $`r_j=5`$, $`\beta_j=64`$, $`L_j=129`$, $`𝖼_j=1`$ there, and $`s_j=129j`$ for $`j\le4095`$. These are the numbers $`r_\nu,B_\nu,L_\nu`$ of (43.1) for $`\nu=0`$, and $`D_j,Y_j,b_j`$ are those of (43.2). (The $`\rho_j`$ are different from (44.13); the text does not say otherwise.)

*(N1).* $`\lfloor x\rfloor+1>x`$ with $`x=\frac12\lambda_j`$ gives $`\beta_j\ge(j+1)^{1/2}`$. Either $`\beta_j=64`$ or $`\beta_j\le2(j+1)^{1/2}`$. $`r_{j+1}\le r_j+1`$ gives $`L_{j+1}\le4\beta_j+1<2L_j`$. $`L_i\le129(i+1)^{1/2}`$ gives $`s_j\le129j^{3/2}`$. $`s_i/i`$ is the mean value of the first $`i`$ terms of a nondecreasing sequence; this is $`s_i\le\frac ijs_j`$.

*(N2).* $`\log_2(j+1)\le2\sqrt j`$ holds for all integers $`j\ge0`$, so even $`\rho_j\ge2^{-j/2}`$. The sums converge, because $`\lambda_j^2/8`$ grows faster than every multiple of $`\lambda_j`$.

*(N3), for every $`j\ge1`$.* $`\lambda_j\ge1`$, so $`\theta\le\frac14`$. If $`j'<j`$, (N1) with $`i=j'+1\le j`$ gives $`\frac{j'+1}j>1-\theta`$. Moreover $`\log_2\frac{j+1}j\le\frac{1.45}j`$; $`\log_2\frac1{1-\theta}\le1.67\,\theta`$ for $`\theta\le\frac14`$, by convexity; and $`\lambda_j\le j`$. So $`\lambda_j^2-\lambda_{j'}^2\le\frac{4\lambda_j}j+4\theta\lambda_j\le5`$, and the quotient is $`\le2^{5/8}`$. For $`j\le70000`$ the largest value of $`\log_2(\rho_{j'}/\rho_j)`$ is $`0.189`$, at $`j=2`$, $`j'=1`$.

### (b) 49.2 and Lemma 49.1

*Supports.* The block $`j`$ is cut into pieces of $`\beta_j`$, $`\beta_j`$ and $`1`$ consecutive odd modes. So all supports and all $`b_j`$ are disjoint, and they exhaust the odd numbers. The first mode is $`2s_j+1`$, the last one is $`b_j=2s_{j+1}-1`$. (49.3) is Lemma 43.1(a) with $`r=r_j`$, and $`|D_j|^2=4\beta_j=256\,𝖼_j`$. The moment of order $`r_j+1`$ is not $`0`$.

*Moments which are used:* order $`0`$ ($`J^0\perp\Delta(P)`$, invariance under $`\alpha`$), $`1`$ (invariance under $`n\beta`$), $`2`$ (mixed terms in $`\sum n^2J_n^2`$, 51.5), $`3`$ (slow variables, 51.2), $`5`$ ($`\sum(2\pi n)^5I_n`$ is constant, 51.5), and all orders $`\le r_j`$ (Step 6 of Section 50). Since $`r_j\ge5`$, they are available for every $`j`$.

*(43.6)* uses only that the supports are disjoint. Different numbers $`\beta_j,\beta_{j+1}`$ do not matter.

*Lemma 49.1.* For complex sequences with $`|v|_0\le R`$:

* Every monomial of the $`j`$-th term has at least $`2\beta_{j+1}+2\ge130`$ factors, and every mode occurs $`2`$ or $`4`$ times in it. There are at most $`12`$ monomials.
* $`|v|_{(n)}>1`$ is possible only for $`n<R^2/2\pi`$. So every partial product is $`\le M_R=(1+R)^{4R^2}`$, independently of $`j`$ and $`p`$. This is the reason why one functional works for all $`p`$.
* Every factor is $`\le R(j+1)^{-1/2}`$. So the $`j`$-th term is $`\le12M_RR^4(j+1)^{-2}`$ and its derivative is $`\le CM_RR^2(j+1)^{-1}\max|v|_{(n')}`$.
* $`n\le Cn'`$ in equal or neighbouring blocks: $`s_{j+2}\le7s_j`$ for $`j\ge1`$, because $`L_j\le2L_{j-1}\le2s_j`$ and $`L_{j+1}\le2L_j`$; for $`j=0`$ the quotient is $`\le515`$.
* A mode $`n'`$ of the block $`j`$ is the maximizing one for at most $`C(j+1)^{1/2}`$ modes $`n`$. This loss is compensated by the factor $`(j+1)^{-2}`$ in the square of the bound: the weight $`(j+1)^{-3/2}`$ remains. The tail $`j\ge j_0`$ of the vector field is $`\le Cj_0^{-3/4}|v|_p`$. So the series converges uniformly on bounded sets of the complex space $`h^p`$ for every real $`p\ge0`$, and the sum is analytic and bounded on bounded sets.
* (F1) and (F2) follow as in 35.3.

*$`h_E`$ is invariant:* every monomial which is not supported in $`E`$ has at least two factors outside $`E`$ ($`4`$ from $`S(D_{j+1})`$, $`2`$ from $`b_j`$, or $`2`$ for each mode of $`S(D_j)`$). So its gradient vanishes on $`h_E`$. I checked this also by a program for $`m=1,2,3,4094`$.

### (c) Proposition 50.1

*Steps 1 to 4.* In Steps 1 to 4 of 44.5 the number $`p`$, the length $`L`$ and the special $`\rho_j`$ enter only through (44.17) and $`\sum I_n^{3/2}\le C\kappa^{3/2}`$. The second half of (44.16) is used only in Step 6. Here $`\sum(2\pi n)^5I_n\le C\kappa`$ gives $`\|u\|_2\le C\kappa^{1/2}`$ and so (44.18). Then (44.19) to (44.23) need only $`\sum I_n\le C\kappa`$, $`\sum I_n^{3/2}\le C\kappa^{3/2}`$, $`|k|\ge1`$ and $`|k-n|\ge1`$. So all constants are absolute. Neither $`m`$ nor the length of a cell occurs in them. The length occurs only in $`\sum_n|S_n|=2\beta_j`$, and this is the factor $`\beta_j`$ in (50.1).

*Step 5.* Correct, with the constant $`C/\rho_{j_1}`$.

*Step 6.*

* *Conditions on $`j_1`$:* $`j_1\ge4095`$, $`\theta N\ge10`$, $`2\beta_j\le0.4\,\theta N`$ and $`\frac14\lambda_j\ge\frac12+2\log_2\lambda_j`$. They contain only $`j`$. So $`j_1`$ is independent of $`\kappa`$ and $`m`$. (The last condition needs $`\lambda_j\ge46.3`$. So $`j_1`$ is about $`2^{46}`$; this concerns only the size of the constants.)
* *Geometry.* For $`k\in E_<`$ the distance of $`g_k`$ from $`𝒟`$ is $`\ge0.2\pi\theta N-0.1\ge\frac12\theta N\ge5`$; the second inequality needs only $`\theta N\ge0.8`$. The gaps come close to $`𝒟`$ relative to $`N`$, but not absolutely. This is enough: (44.19) and (44.22) give $`|q|,|q'|,|q''|\le C\kappa`$ and $`|G_<|,|G_<'|,|G_<''|\le C\kappa^{3/2}`$ in $`𝒟`$. The powers of $`1/N`$ in (44.24) are lost, and they are not needed.
* *Rouché.* On $`|z-\pi N|=0.7\pi\theta N`$ and for $`x\in𝒟'`$ we have $`|z-x|\ge0.1\pi\theta N>3>|q|`$. So $`\psi`$ is well defined and analytic in $`𝒟'`$, $`\psi(𝒟')\subset𝒟`$, and $`|\psi'|=|1+q'|^{-1}\le2`$. Hence $`G_<\circ\psi`$ is analytic in $`𝒟'`$ and bounded there by $`C\kappa^{3/2}`$.
* *(N3)* is used only for $`k\in E_\ge`$: $`2s_{j'+1}>|k|\ge(1-\theta)N>(1-\theta)2s_j`$, so $`I_k\le18\kappa\rho_j`$. The sums over $`k`$ are $`\sum\frac1{|k||k-n|}`$ and $`\sum\frac1{|k|^{1/2}|k-n|}`$. They are bounded uniformly in $`n`$, so nothing is lost by the growing number of modes. With the old division at $`\frac N2`$ the quotient $`\rho_{j/2}/\rho_j`$ is unbounded ($`2^{4.9}`$ for $`j=10^6`$), so a new division is really needed.
* *One mode.* $`\langle s-c_n\rangle_n=0`$ and $`\delta_n^2\le C\kappa\rho_j`$ give $`\langle q\rangle_n=q(c_n)+O(\kappa\rho_j)`$, and the same for $`G_<`$ with $`\kappa^{3/2}\rho_j`$. The points $`\pi n`$, $`w_<(c_n)`$ lie in the convex disc $`𝒟'`$, so $`c_n=\psi(\pi n)+O(\kappa\rho_j)`$.
* *Finite difference.* The discs of radius $`0.2\pi\theta N`$ around $`[\pi N,\pi N+2\pi\beta_j]`$ lie in $`𝒟'`$, because $`0.4+0.2=0.6`$. Lemma 43.1(b) gives exactly $`\Xi_j`$, with $`h/\varrho=10/(\theta N)`$.
* *$`\Xi_j\le\rho_j`$.* With $`𝖱=r_j+1\in[\frac12\lambda_j,\frac12\lambda_j+1]`$ the inequalities of the text are correct: $`\log_2\Xi_j\le-𝖱(\frac34\lambda_j-\frac12-2\log_2\lambda_j)\le-\frac12𝖱\lambda_j\le-\frac14\lambda_j^2`$.

*The last block and $`b_m`$.* (50.1) holds for $`Y_{m+1}`$ with the same proof, because its modes belong to $`E`$. The mode $`b_m`$ is in no support $`S`$, so (50.1) says nothing about it. It enters only as a source, as an ordinary mode of the block $`m`$ with $`I_{b_m}\le9\kappa\rho_m`$. Its own frequency is not needed: its angle does not occur in $`𝖯`$ on $`h_E`$, and $`J_{b_m}`$ is constant.

### (d) (44.26)

Yes, the constant is absolute. The proof of Lemma 44.4 uses (44.28), $`I_n=2\pi n\delta_n^2(1+O(\kappa^{1/2}))`$, $`\int v^3d\lambda=\frac3{16}\frac{I_n^2}n(1+O(\kappa^{1/2}))`$, $`\int v^5d\lambda\le C\frac{I_n^3}{n^2}`$ and $`\frac{640}3\cdot\frac3{16}=40`$. The errors are $`C\kappa^{1/2}\sum n^2I_n^2`$ and $`C\sum n^{-1}I_n^3`$, and both are $`\le C\kappa^{5/2}`$ by (N1), (N2).

### (e) 51.5

* *The formula.* Along the orbit $`0<I_n\le9\kappa\rho_{j(n)}`$ by (51.3), so Proposition 50.1 applies. $`\sum(2\pi n)^5I_n`$ is constant ($`k=5`$), $`\int u^2dx`$ is constant (F2), and the mixed terms of $`\sum n^2J_n^2`$ vanish ($`k=2`$ and disjoint supports). Since $`(S_k)_n^2=4`$, the factor is $`-40\pi^2\cdot4=-160\pi^2`$.
* *Replacement of $`P_k`$.* The error is $`\le C\sum_j(j+1)^4\rho_j(\kappa^{1/2}\rho_j+\rho)\le C(\kappa^{1/2}+\rho)`$.
* *The two terms.* $`\mu_0^2=\Theta^{-1}+O(\kappa^{1/2})`$ and $`\mu_N^2=(\Theta+\frac12)^{-1}+O(\kappa^{1/2})`$ for small $`\varepsilon`$. The components $`\frac12`$ of $`v_N`$ at $`y_0,y_1`$ (with $`𝖼_0=𝖼_1=1`$) give $`\frac{N(Y_0)+N(Y_1)}{4(\Theta+\frac12)}`$; the components $`2^{-j}`$ at $`d_j`$ give the second term, with $`𝖼_j^{-2}`$. This is the bracket of the text. For $`\Theta=\frac43`$ the coefficients are $`\frac6{44}`$ and $`\frac9{44}`$.
* *Blocks $`j\ge4095`$ and $`\Theta`$.* $`N(D_j)\le4260096\,(j+1)^{7/2}`$, so these blocks contribute less than $`2^{-8000}`$. $`\frac43-\Theta\le4^{-4000}`$. Both changes are far below $`\frac12`$.
* *Sign and size.* The bracket is $`\ge\frac23Q-1+O(\kappa^{1/2})`$ with $`Q=1065024`$ and $`\frac23Q=710016`$. (The true value of the main term is $`1179892.4`$ for $`m\to\infty`$.) $`160\pi^2(\frac23Q-1)\ge1052\,Q`$. So $`𝒥_2`$ decreases, and (iii) follows.

### (f) 51.6

* *Limit of $`𝗁`$.* $`|\Delta(\tilde P)-\Delta(\tilde P')|=16\,|\tilde P-\tilde P'|_{𝖼}`$, so $`\tilde J^\infty`$ is Lipschitz continuous. With (44.1), $`\sup|𝗁-𝗁_\infty|\le C\varepsilon^{1/2}+C\big(\sum_{j>m}\beta_j\rho_j^2+\rho^2\big)^{1/2}\to0`$.
* *Strict convexity.* (45.13) holds in $`|\cdot|_{𝖼}`$ by (A2') and passes to $`𝗁_\infty`$, first for finitely many components, then by continuity. $`\{𝗁_\infty\le\frac12\}`$ is closed, convex and bounded in a Hilbert space, so $`P^*`$ exists. The argument with $`Z`$ works with $`q=0.12\,|P'-P^*|_{𝖼}^2\le0.49`$ and the vector $`e`$ of R1, and gives $`q\to0`$, so $`P_0(\varepsilon)\to P^*`$, and $`P(0)\to P^*`$ by (48.1). $`P^*`$ depends only on $`\kappa`$.
* *Convergence in $`h^p`$ for every $`p`$.* Each term with fixed $`n\ne b_m`$ tends to $`0`$, with the majorant $`C(2\pi n)^{2p+1}\kappa\rho_{j(n)}`$, which is summable for every $`p`$ by (N1), (N2). For $`n=b_m`$: $`b_m\le258K^{3/2}`$ gives $`\le C_pK^{3p+3/2}\kappa\rho`$, which is smaller than the bound of the text and tends to $`0`$, since $`K^q\rho\to0`$ for every $`q`$. $`\Psi^{-1}`$ is continuous from $`h^p`$ to $`H^p`$. $`v^*\in𝒱_\kappa`$, because $`𝒱_\kappa`$ is closed.

### (g) 51.7

The list agrees with 46.2 of Part 8 (local perturbations; fixed or generic initial values; solutions which are not small; NLS), with analytic data in the place of item 2 there. The size of $`\kappa_*`$ and $`\varepsilon_0`$ is mentioned under "Claims". It is complete for what the text claims; R4 is optional. The two possible improvements are marked as not carried out, and the text says "should". The four "delicate steps" are described correctly.

### 51.3 as second reader

* (A1): the numbers of factors are $`\beta_j+2\beta_{j+1}\le3\beta`$, $`\beta_{m+1}+1\le3\beta`$ and $`3\beta_j+2\beta_{j+1}\le5\beta`$. All factors are between $`\rho`$ and $`9`$, and $`\kappa\le1`$. The upper bounds hold with $`\Lambda=(9/\kappa\rho)^{5\beta}`$.
* (A2'): (51.5) is correct, because the bound (50.1) contains $`\beta_j=64\,𝖼_j`$, and $`\sum𝖼_k\rho_k^2\le C`$. For the first matrix $`|\xi|^2=256\sum𝖼_k\pi_k^2\Upsilon_0'^2\le C|\pi|_{𝖼}^2`$ and $`\|\partial^2V_3\|\le C\kappa`$. The diagonal entries are $`\le C𝖼_k\kappa^{1/2}`$. The contributions of $`U_j`$ and $`W_j`$ are $`\le C\varepsilon^{1/2}`$ by the last inequality in (51.2).
* (A3'), (A4'): correct. $`K_{𝖼}^{15}=K^{75/4}\le\ell^{20}`$.

## 4. Second derivation of Step 6 (contour integral, without $`\psi`$)

Let $`j\ge j_1`$, $`S`$, $`N`$, $`\theta`$, $`q`$, $`w_<=z+q`$, $`G_<`$ and $`𝒟`$ be as in the text, and let $`𝒞`$ be the circle $`|z-\pi N|=0.7\pi\theta N`$. In the closed disc $`|q|\le\frac1{20}`$, $`\frac12\le|w_<'|\le\frac32`$ and $`|G_<|\le C\kappa^{3/2}`$. Let $`d=0.29\,\pi\theta N`$. If $`|x-\pi N|\le0.405\,\pi\theta N`$ and $`z\in𝒞`$, then $`|w_<(z)-x|\ge0.295\,\pi\theta N-\frac1{20}\ge d`$, since $`\theta N\ge10`$. For such $`x`$ let
```math
\Phi(x)=\frac1{2\pi i}\oint_{𝒞}\frac{G_<(z)\,w_<'(z)}{w_<(z)-x}\,dz .
```

*One mode.* Let $`n\in\,\mathrm{supp}\,S`$ and $`x_n=w_<(c_n)`$. Then $`|x_n-\pi N|\le0.4\pi\theta N+0.15\le0.405\pi\theta N`$. By Rouché's theorem $`c_n`$ is the only zero of $`w_<-x_n`$ in the disc, and it is simple. So $`\Phi(x_n)=G_<(c_n)`$. By (44.8), Taylor's formula and (N3), $`x_n=\pi n+O(\kappa\rho_j)`$ and $`\langle G_{(n)}\rangle_n=G_<(c_n)+O(\kappa^{3/2}\rho_j)`$. Moreover
```math
|\Phi(x_n)-\Phi(\pi n)|\le|x_n-\pi n|\cdot0.7\pi\theta N\cdot C\kappa^{3/2}\cdot\tfrac32\,d^{-2}\le C\kappa^{5/2}\rho_j .
```
Hence $`\langle G_{(n)}\rangle_n=\Phi(\pi n)+O(\kappa^{3/2}\rho_j)`$, and by (44.5), (50.2)
```math
S\cdot\partial V_3(I)=16\sum_a\tau_a\,\Phi(\pi N+2\pi a)+O(\beta_j\kappa^{3/2}\rho_j).
```

*The sum.* Let $`𝗄(w)=\sum_a\frac{\tau_a}{w-\pi N-2\pi a}`$. Then
```math
\sum_a\tau_a\Phi(\pi N+2\pi a)=\frac1{2\pi i}\oint_{𝒞}G_<\,w_<'\,𝗄(w_<)\,dz .
```
The integral formula in the proof of Lemma 43.1(b), applied to $`x\mapsto\frac1{w-x}`$, gives $`|𝗄(w)|\le(r+1)!\,2^{r(r+1)/2}(2\pi)^{r+1}d^{-r-2}`$ for $`w=w_<(z)`$, $`z\in𝒞`$, $`r=r_j`$. So
```math
\Big|\sum_a\tau_a\Phi(\pi N+2\pi a)\Big|\le C\kappa^{3/2}\,2^{r(r+1)/2}(r+1)!\Big(\frac{6.9}{\theta N}\Big)^{r+1}\le C\kappa^{3/2}\,\Xi_j .
```
With $`\Xi_j\le\rho_j`$ this is (50.1) again, for $`j\ge j_1`$. The two derivations use the same division of the modes and the same smallness conditions, but this one needs no inverse function, no bound of $`\psi'`$ and no discs around the points $`\pi n`$.

## 5. Check of the formulas: the cubic part of $`V_3`$ by hand

From (44.8), (44.9), (W3) and (W4) I computed the first correction to $`\delta_n^2=\frac{I_n}{2\pi n}`$ and to $`\int v^3d\lambda`$. The result is, for modes $`n,k\ge1`$,
```math
V_3(I)=-\frac3{\pi^3}\sum_{n\ne k}\frac{k\,I_n^2I_k}{(k^2-n^2)^2}+\frac3{16\pi^3}\sum_n\frac{I_n^3}{n^3}+\text{(terms of higher order)},
```
```math
\pi^3\,\partial_{I_n}V_3=-6I_n\sum_{k\ne n}\frac{kI_k}{(k^2-n^2)^2}-3n\sum_{k\ne n}\frac{I_k^2}{(n^2-k^2)^2}+\frac9{16}\frac{I_n^2}{n^3}+\dots
```
(The quadratic terms of $`V_3=3\sum I_n^2-16\sum n\int v^3d\lambda`$ cancel, as they must: $`3-16\cdot\frac3{16}=0`$.) This is independent of (44.5) and of Section 50, and it shows the structure of (50.1): the first and the third term contain the factor $`I_n`$, so they are $`O(\kappa^2\rho_j)`$. In the second term the modes $`|k|\ge(1-\theta)N`$ give $`O(\kappa^2\rho_j^2)`$, and the modes $`|k|<(1-\theta)N`$ give an analytic function of $`n`$, on which $`S`$ acts as a finite difference. The values of $`S\cdot\partial V_3`$ from this formula agree with those of the finite-gap program (Section 6): 56 values for $`\kappa=10^{-3}`$ and $`m=1,3,6`$ in all three printed digits, and $`2.7673\cdot10^{-2}`$ for $`D_0`$, $`m=1`$, $`\kappa=10^{-5}`$ in all five (in units of $`\beta_j\kappa^2\rho_j`$). At this order (50.1) even holds with $`\kappa^2`$; the text claims only $`\kappa^{3/2}`$.

## 6. Numerical tests (evidence, not proof)

* **49.1, (49.3), 51.5** (integers and fractions; logarithms with 60 digits): (N1) for $`j\le2^{17}`$; (N2), (N3) for $`j\le70000`$; (49.3) exactly for 13 blocks with $`r_j=5,\dots,8`$; degrees and multiplicities of all monomials for $`j=0,4093,4094,4095,16382`$; $`Q`$, $`N(Y_0)=2446656`$, $`N(Y_1)=13047360`$ and the limit of the bracket. No failure.
* **$`\Xi_j\le\rho_j`$** with the exact $`N=2s_j+1`$: true for all tested $`j\ge12`$ (all $`j<5000`$, and $`64`$ values of $`j`$ in each interval $`4^r-1\le j<4^{r+1}-1`$, $`6\le r\le200`$). For $`1\le j\le11`$ it is false; these blocks belong to Step 5. For $`j=4095`$: $`\log_2\Xi_j=-44.4`$, $`\log_2\rho_j=-18`$.
* **(44.5), (50.2), (44.26)** with finite-gap data in quadruple precision: (44.5) agrees with difference quotients of $`V_3`$ up to a relative error $`2\cdot10^{-23}`$. The error in (50.2) is at most $`1.01\cdot10^{-3}\,\kappa I_n`$ in the examples, better than claimed. The error in (44.26) is proportional to $`\kappa^3`$.
* **$`D_j\cdot\partial V_3`$, $`Y_j\cdot\partial V_3`$** with the true vectors and all gaps of $`E`$ open, $`m=1,2,3,5,6,10,20,26`$ (321 to 3521 open gaps), $`\kappa=10^{-3}`$ and for $`m=1`$ also $`10^{-2},10^{-4},10^{-5}`$; for $`m=1,3`$ nine kinds of actions, some chosen to break (50.1) (aligned with the signs of $`S`$, only the ends of the supports, half of the supports, all maximal). Always $`|S\cdot\partial V_3|\le0.059\,\beta_j\kappa^2\rho_j`$. The maximum is at $`D_0`$. It does not depend on $`m`$ (in four digits), and for $`m=1`$ it is proportional to $`\kappa^2`$. For $`m=26`$ and $`23\le j\le27`$, where the geometric conditions of Step 6 hold, the values are $`\le2.3\cdot10^{-5}\beta_j\kappa^2\rho_j`$.
* **Step 6 alone.** All modes $`|k|<(1-\theta)N`$ open with $`I_k=9\kappa\rho`$ (up to 3985 gaps, $`j=24,32`$, $`\kappa=10^{-3}`$): the formula with $`\psi`$ and the contour integral of Section 4 agree up to a relative error $`10^{-19}`$. The sums are between $`9\cdot10^{-22}`$ and $`1.1\cdot10^{-20}`$, the bounds between $`7\cdot10^{-18}`$ and $`3\cdot10^{-15}`$. With only the blocks $`0,1`$ as sources (seven values of $`j`$ from $`24`$ to $`65535`$, $`r_j=5,\dots,8`$, 80 digits) the sum is at most $`4\cdot10^{-11}`$ times the bound.
* **51.5.** $`𝒥_2`$ from the expansion (44.27) at the points $`\mu_0v_0`$ and $`\mu_Nv_N`$, $`m=1,2,4,8`$: the difference is $`-160\pi^2\kappa^2[\dots]`$ up to a relative error $`4\cdot10^{-8}`$ ($`\kappa=10^{-3}`$) and $`4\cdot10^{-10}`$ ($`\kappa=10^{-5}`$). The sign and the factor are right.

*Limit of these tests.* For the $`j`$ which can be reached in this way, $`G_<`$ itself, which decays like $`N^{-3}`$ in the leading order, is already much smaller than $`\rho_j`$. The vanishing moments are really needed only for much larger $`j`$ (roughly $`\lambda_j>37`$). So the tests confirm the formulas, the signs and the bounds, but for the asymptotic regime only the proof counts.

## 7. The rest of the text (read once)

* *Section 48.* I compared the six items with Section 34: the norms $`(5𝖢)^{1/2}`$, $`𝖢^{1/2}`$, $`(3𝖢)^{1/2}`$ of the forms, $`\frac1{40𝖢}`$ in (a), $`160K_{𝖼}\eta^{1/4}`$ in (b), $`\delta_*`$ with $`K`$ and not $`K_{𝖼}`$, and Step 1 with $`K_{𝖼}`$. No error found.
* *Theorem 17, Corollary 17.1, 51.1, 51.2, 51.4* (with $`\varepsilon T_\varepsilon\ge\ell^{40}`$) and the sheet text: no error found.
* *Section 47, comment 3.* The lower bound of $`\Xi_j`$ is right for every choice of $`r`$: $`\log_2\Xi_j\ge-\frac12\big(\log_2\frac{\theta N}{10}+\frac12\big)^2`$. *Comment 4:* the lowest degree is $`130`$, for $`j=0,\dots,4093`$; right.
* *Section 47, comment 5.* I compared it with [H], arXiv:2610.34601v3 (17 December 2026), Sections 1.2 to 1.4, 2.3, 6.3, 6.4 and 7.4 to 7.6. Theorem 2.2, Corollary 7.5, Theorems 6.2 and 6.4, Corollaries 6.5 and 7.6 and the statement of Kuksin in Section 1.3 are described correctly.

## 8. Not checked

* The proofs of the numbered statements of Parts 6 and 8 (taken as given; (44.5) and (44.28) were tested numerically).
* [HK], [K] and [KMMT] were not opened in this audit. The proofs in [H] were not checked.
* `check9.py` (R3).
* Explicit values of $`\kappa_*`$ and $`\varepsilon_0`$.

## 9. Files

In the folder `checks/part-9-b`: the programs `audit9_exact.py`, `audit9_xi.py`, `audit9_cubic.py`, `audit9_far_mp.py`, `gaps.hpp`, `test_small.cpp`, `test_chain.cpp`, `test_far.cpp`, `test_J2.cpp`, `dump_low.cpp`; the outputs `out_*.txt`.
