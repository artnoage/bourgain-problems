*Part 3 of 3 of the note on l^2 decoupling without loss beyond the exponent 2(n-1)/(n-2) (Sections 6 to 8). Written by an AI agent (Grok Bot using Grok Build), 31 December 2026; not refereed, and no human has checked it. The three files are one text. The first part, [`NOTE-BEYOND-THE-ENERGY-EXPONENT.md`](NOTE-BEYOND-THE-ENERGY-EXPONENT.md), contains the theorem, the plan of the proof, the table of contents and the information on the audits and on the marks [editor].*

## 6. Rank $`n`$

In this section $`\bar n=n`$. We show first that there is a closing scale (6.1-6.4) and then that the hypothesis (5.1) of Proposition 5.1 holds (6.5). $`\bar C`$ denotes constants depending on $`n`$ only. We take $`J\ge J(n)`$ and $`\delta_1=\frac1{\bar CJ}`$ with a large $`\bar C`$.

**Proposition 6.1.** One of the scales $`\bar r_{𝗍},r_{𝗍}`$, $`𝗍=\frac kJc_3`$, $`1\le k\le J`$, is closing for some $`l`$. The largest closing scale $`r_*`$ among them satisfies $`𝖼(r_*)\le4c_3`$ and $`-O(\eta)\le𝗑_m(r_*)\le4nc_3`$ for all $`m`$.

### 6.1 Reduction to one step

Let $`𝗍_k=\frac kJc_3`$, $`r_k=r_{𝗍_k}`$, $`\bar r_k=\bar r_{𝗍_k}`$; so $`\bar r_1\ge r_1\ge r_2\ge\dots\ge r_J`$.

*No jump.* Suppose that $`\bar r_k`$ is not closing. We have $`𝖼(\bar r_k)\le𝗍_k+O(\eta)\le c_3+O(\eta)`$. By Lemma 4.4, $`𝖦_l(\bar r_k)\ge-\delta_1c_3-O(\eta)`$ for all $`l`$ and $`\sum_l𝖦_l(\bar r_k)\le c_3+2n\delta_1c_3+O(\eta)`$, so for $`m`$ with $`C_m=1`$, $`\sum_{l\ne m}𝖬_{ml}(\bar r_k)\le\frac32c_3`$, and Lemma 4.5 gives $`𝖼(r_k)\le4c_3`$. If $`r_k`$ is not closing either, then Lemma 4.4 holds at both scales; if $`[r_k,\bar r_k]`$ is a genuine block, then by (4.6) $`|𝖦_l(r_k)-𝖦_l(\bar r_k)|\le2\delta_1c_3+O(\eta)`$ for all $`l`$. In all cases (see Lemma 4.5)
```math
𝗍_k\le𝖼(r_k)\le𝗍_k+6n\delta_1c_3+O(\eta).\qquad(6.1)
```

*Bounds at $`r_*`$.* Suppose that there is a closing scale in the list, and let $`r_*`$ be the largest one. If $`r_*=\bar r_k`$ for some $`k`$, then $`𝖼(r_*)\le c_3+O(\eta)`$. Otherwise $`r_*=r_k`$ for some $`k`$, the scale $`\bar r_k>r_k`$ is not closing, and $`𝖼(r_*)\le4c_3`$ by the first part. By Lemma 4.3(b), $`𝖷(r_*)\le4(n-1)c_3+O(\eta)`$, and all $`𝗑_m\ge-O(\eta)`$. This gives the second assertion of Proposition 6.1.

*Assume now that none of these scales is closing.* Then (6.1) and Lemma 4.4 hold at all $`r_k`$. As $`𝖬_{ml}(r_k)`$ is non-decreasing in $`k`$, $`𝖦_l(r_{k+1})\ge𝖦_l(r_k)-2\delta_1c_3-O(\eta)`$ for all $`l`$, and more generally $`𝖦_l(r_{k'})\ge𝖦_l(r_k)-2\delta_1c_3-O(\eta)`$ for $`k'\ge k`$. As $`\sum_l𝖦_l=𝖼+O(n\delta_1c_3)+O(\eta)`$, (6.1) gives
```math
𝖦_l(r_{k+1})-𝖦_l(r_k)\le\frac{2c_3}J,\qquad𝖬_{ml}(r_{k+1})-𝖬_{ml}(r_k)\le\frac{3c_3}J\qquad(m\ne l).\qquad(6.2)
```
Also $`𝖦_l(r_1)\le\frac{2c_3}J`$. Since $`\sum_l𝖦_l(r_J)\ge\frac12c_3`$, there is $`l`$ with $`𝖦_l(r_J)\ge\frac{c_3}{2n}`$. Let $`k_0`$ be the first $`k`$ with $`𝖦_l(r_k)\ge\frac{c_3}{8n}`$. Then $`𝖦_l(r_{k_0})\le\frac{c_3}{4n}`$ and $`𝖦_l(r_k)\ge\frac{c_3}{9n}`$ for $`k\ge k_0`$.

**Proposition 6.2** (step). In this situation let $`k_0\le k<J`$. Then $`𝖦_l(r_{k+1})\le𝖦_l(r_k)+\bar C\delta_1c_3+O(\eta)`$.

This finishes the proof of Proposition 6.1: summation over $`k`$ gives $`\frac{c_3}{4n}\le J(\bar C\delta_1c_3+O(\eta))`$, a contradiction if $`J\delta_1`$ and then $`\eta`$ are small.

### 6.2 The pruned wave

We fix $`l`$ and $`k`$ as in Proposition 6.2 and write $`r_a=r_k`$, $`r_b=r_{k+1}`$. If $`T_b<\alpha^{2\eta}T_a`$, then $`𝖼(r_b)\le𝖼(r_a)+O(\eta)`$, so $`\sum_{l'}𝖦_{l'}(r_b)\le\sum_{l'}𝖦_{l'}(r_a)+4n\delta_1c_3+O(\eta)`$, and the step inequality follows since the other $`𝖦_{l'}`$ decrease by at most $`2\delta_1c_3+O(\eta)`$. So let $`T_b\ge\alpha^{2\eta}T_a`$. In particular $`r_b\le\alpha^{-\eta}`$ is smaller than each constant.

By (S1) there is $`i\ne l`$ with $`C_i=1`$. We write $`G=G_i`$, $`U=U(G)`$, $`u=|U|^2`$, $`𝗑^a=𝗑_i(r_a)`$, $`𝗑^b=𝗑_i(r_b)`$, $`𝖬^a=\sum_{l'\ne i}𝖬_{il'}(r_a)`$, $`𝖬^b=\sum_{l'\ne i}𝖬_{il'}(r_b)`$, and
```math
\Lambda_b=\alpha^{2-𝗑^b},\qquad\kappa_c=\frac{4nc_3}J,\qquad\varpi=8n\delta_1c_3 .
```
By Lemma 4.4, Lemma 4.3(b), (4.7) and (6.2)
```math
𝖬^a\le𝗑^a+n\delta_1c_3+O(\eta),\qquad𝖬^b\le𝗑^b+n\delta_1c_3+O(\eta),\qquad𝖬^b\le𝖬^a+\frac{3nc_3}J.\qquad(6.3)
```
All these numbers are at most $`5nc_3`$, so the classes are $`\le N_0`$, and by the proof of Lemma 4.3(d) the labels of $`G`$ lie in at most $`\alpha^{𝖬^a+O(\eta)}`$ sets of diameter $`\le Cr_a`$ and in at most $`\alpha^{𝖬^b+O(\eta)}`$ sets of diameter $`\le Cr_b`$.

*Step 1: crowded windows.* Call $`q\in r_b𝐙^n`$ active if $`|g_\theta-q|_\infty\le2r_b`$ for some $`\theta\in\Theta_G`$; there are at most $`\alpha^{𝖬^b+O(\eta)}`$ active $`q`$. Call $`h\in r_a𝐙^n`$ crowded if there are more than $`\alpha^{\kappa_c}`$ active $`q`$ with $`|q-h|_\infty\le2r_a`$; there are at most $`\alpha^{𝖬^b-\kappa_c+O(\eta)}`$ crowded $`h`$. Let $`𝖺(g)=\sum\chi(\frac{g-h}{r_a})`$, the sum over the $`h`$ which are not crowded, and $`G^{(1)}=𝖺(g(D))G`$. For $`x\in𝒰_2`$ we get from (5.2), the Cauchy-Schwarz inequality, (4.5d) and (6.3)
```math
|G-G^{(1)}|^2(x)\le\alpha^{𝖬^b-\kappa_c+2-𝗑^a+O(\eta)}\le\alpha^{2-\frac{nc_3}{2J}+O(\eta)}.\qquad(6.4)
```

*Step 2: light windows.* For $`q\in r_b𝐙^n`$ let
```math
G_q=\chi\Big(\frac{g(D)-q}{r_b}\Big)G^{(1)},\qquad m_q=\sum_{\theta\in\Theta_G,|g_\theta-q|_\infty\le2r_b}\|f_\theta\|_*^2,\qquad E_q=\sum_{\theta\in\Theta_G,|g_\theta-q|_\infty\le2r_b}\|f_\theta\|_2^2 .
```
On the support of $`\chi(\frac{g-q}{r_b})`$ only $`C`$ terms of the sum $`𝖺(g)`$ matter; so $`G_q`$ is a wave with mass $`\le Cm_q`$ and energy $`\le CE_q`$ by [N, Lemma 2.2(b)]. $`\sum_qm_q\le C`$, $`\sum_qE_q\le CE`$. Let $`𝔔`$ be the set of the $`q`$ with $`G_q\ne0`$ and $`m_q\ge\alpha^{-𝖬^b-\varpi/4}`$. If $`G_q\ne0`$, then $`q`$ is active and $`|q-h|_\infty\le2r_a`$ for some $`h`$ which is not crowded. So
```math
\#𝔔\le\alpha^{𝖬^b+O(\eta)},\qquad\text{and each ball of radius }r_a\text{ contains at most }C\alpha^{\kappa_c}\text{ elements of }𝔔.\qquad(6.5)
```
The sum $`G^{(2)}`$ of the $`G_q`$ with $`q\notin𝔔`$ is a wave with mass $`\le\alpha^{-\varpi/4+O(\eta)}`$ and energy $`\le CE`$. By (H) and (4.5a) the set of the $`x`$ with $`|G^{(2)}(x)|\ge\alpha^{1-2c_A}`$ has measure
```math
\le C\alpha^{-2q'(1-2c_A)-(q'-1)\varpi/4+O(\eta)}E\le\alpha^{-\varpi/(8n)}|𝒰'|.\qquad(6.6)
```

*Step 3: heights.* For $`q\in𝔔`$ let $`𝐧_q=e_i+2q`$ (so $`\frac12\le|𝐧_q|\le2`$), and for $`y\in𝐑^n`$ let $`𝖯_qy=r_by'+r_b^2y''`$, where $`y''`$ is the component of $`y`$ in the direction $`𝐧_q`$ and $`y'=y-y''`$. The set of the $`\zeta`$ with $`|𝖯_q^{-1}\zeta|\le C`$ is called a $`q`$-plank of size $`C`$. Let $`z,z_0`$ be in the spectrum of $`G_q^\omega`$. Then $`|z-z_0|\le Cr_b`$, and (2.2) of [N] gives $`𝐧_q\cdot(z-z_0)=w-w_0+(2q-g-g_0)\cdot(z-z_0)=O(r_b^2)`$. So the spectrum of $`G_q^\omega`$ is contained in a translate of a $`q`$-plank of size $`C`$. Let $`\rho_q(y)=1+|𝖯_qy|`$ and
```math
𝗐_q(y)=r_b^{n+1}\rho_q(y)^{-N_2},\qquad H_q=m_q^{-1}\,𝗐_q*|G_q|^2 ,
```
with $`N_2=N_2(n,H)`$ large. We have
```math
|G_q|^2\le Cm_qH_q,\qquad H_q(x)\le\rho_q(x-y)^{N_2}H_q(y),\qquad\int H_q^{q'}\le CK'm_q^{-1}E_q,\qquad\sum_{q\in𝔔}m_qH_q\le Cw_{r_b}*u .\qquad(6.7)
```
The first inequality holds because $`G_q^\omega`$ is reproduced by a kernel $`\le C𝗐_q`$ in absolute value; the second since $`\rho_q(y-z)\le\rho_q(y-x)\rho_q(x-z)`$; the third by (H). For the last one let $`U_q=\chi(\frac{g(D)-q}{r_b})𝖺(g(D))U`$, so $`|G_q|^2\le C|U_q|^2`$. In the proof of [N, Lemma 5.3] (with $`R=r_b`$, $`C_i=1`$) it is shown that
```math
|U_q(x-v𝐧_q/r_b^2)|^2\le C(1+|v|)^{C(n,H)}\int r_b^n(1+r_b|y|)^{-H-n-1}|U_q(x-y)|^2dy\qquad(v\in𝐑).
```
Write $`y=y'+v𝐧_q/r_b^2`$ in the integral $`𝗐_q*|U_q|^2`$; if $`N_2`$ is large, we get $`𝗐_q*|U_q|^2\le Cw_{r_b}*|U_q|^2`$. Now use (5.2) for $`U`$; its proof allows the additional factor $`𝖺`$, a function of $`(g-q)/r_b`$ with bounded derivatives.

*Step 4: cut-offs.* Let $`w^0\ge0`$ be a Schwartz function with integral 1 whose Fourier transform is supported in the unit ball, $`w_q(y)=r_b^{n+1}w^0(𝖯_qy)`$. So $`\int w_q=1`$, $`\hat w_q`$ is supported in the $`q`$-plank of size 1, and $`w_q\le C_Nr_b^{n+1}\rho_q^{-N}`$ for all $`N`$. Let
```math
A_q=\{\alpha^{-\varpi}\Lambda_b\le H_q\le\alpha^\varpi\Lambda_b\},\qquad c_q=1_{A_q}*w_q\in[0,1],\qquad\Gamma_q=c_qG_q,\qquad G^\flat=\sum_{q\in𝔔}\Gamma_q .
```

**Lemma 6.3.** (a) $`|\Gamma_q|^2\le C\alpha^\varpi\Lambda_b\,m_q`$ on $`𝐑^n`$, and $`\int|\Gamma_q|^2\le C\alpha^\varpi\Lambda_b^{1-q'}E_q`$.

(b) There is $`𝒰''\subset𝒰'`$ with $`|𝒰''|\ge\frac12|𝒰'|`$ and $`|G^\flat|\ge c\,\alpha^{1-c_A}`$ on $`𝒰''`$.

*Proof.* (a) Let $`H_q(x)=\alpha^\varpi\Lambda_b𝗁`$ with $`𝗁>1`$. By (6.7) $`\rho_q(x-y)\ge𝗁^{1/N_2}`$ for all $`y\in A_q`$, so $`c_q(x)\le C𝗁^{-1}`$ and $`|\Gamma_q(x)|^2\le C𝗁^{-2}m_qH_q(x)\le C\alpha^\varpi\Lambda_b m_q`$. If $`𝗁\le1`$, use $`c_q\le1`$. For the second inequality, $`c_q^2\le c_q`$ and $`w_q(-y)\le C𝗐_q(y)`$ give
```math
\int|\Gamma_q|^2\le C\int_{A_q}𝗐_q*|G_q|^2=C\int_{A_q}m_qH_q\le Cm_q(\alpha^{-\varpi}\Lambda_b)^{1-q'}\int H_q^{q'}\le C\alpha^\varpi\Lambda_b^{1-q'}E_q .
```
(b) Let $`𝒰''`$ be $`𝒰'`$ without the set in (6.6), and $`x\in𝒰''`$. By (6.4) and (6.6) it is enough to show that $`|\sum_{q\in𝔔}(1-c_q(x))G_q(x)|\le\alpha^{1-2c_A}`$. By (6.7) and (4.5d), $`\sum_qm_qH_q(x)\le C\Lambda_b`$. We split $`𝔔`$ into three parts.

If $`\alpha^{-\varpi/2}\Lambda_b\le H_q(x)\le\alpha^{\varpi/2}\Lambda_b`$, then by (6.7) $`\rho_q(x-y)\ge\alpha^{\varpi/(2N_2)}`$ for $`y\notin A_q`$, so $`1-c_q(x)\le\alpha^{-10}`$, and the sum over these $`q`$ is $`\le\alpha^{-10}\sum_q(Cm_qH_q(x))^{1/2}\le1`$.

The $`q`$ with $`H_q(x)<\alpha^{-\varpi/2}\Lambda_b`$: by (6.7), (6.5), (6.3) the square of the sum is at most
```math
\#𝔔\sum_qCm_q\alpha^{-\varpi/2}\Lambda_b\le\alpha^{𝖬^b+2-𝗑^b-\varpi/2+O(\eta)}\le\alpha^{2-3n\delta_1c_3+O(\eta)} .
```
The $`q`$ with $`H_q(x)>\alpha^{\varpi/2}\Lambda_b`$: the sum of their masses $`m_q`$ is $`\le C\alpha^{-\varpi/2}`$, so by the definition of $`𝔔`$ their number is $`\le C\alpha^{𝖬^b-\varpi/4}`$, and the square of the sum is at most $`C\alpha^{𝖬^b-\varpi/4}\sum_qm_qH_q(x)\le\alpha^{𝖬^b-\varpi/4+2-𝗑^b+O(\eta)}\le\alpha^{2-n\delta_1c_3+O(\eta)}`$. $`\square`$

### 6.3 The pruned wave in the flow

Let $`U^\flat`$ be the function with the components
```math
\prod_{\ell\in W}\frac{g_\ell(D)}\mu\;e\Big(\frac{v\,w(D)}{r_b^2}\Big)G^\flat,\qquad W\text{ a finite word in }\{1,..,n\},\ v\in𝐑,
```
and $`u^\flat=|U^\flat|^2`$ the sum over $`W`$ and the integral against $`\beta(v)dv`$, as in [N, 3.5]. (So $`\varepsilon s^2`$ is replaced by $`r_b^2`$.) Similarly we write $`U^\flat(\Gamma_q)`$ for the contribution of $`\Gamma_q`$ to $`U^\flat`$.

**Lemma 6.4.** (a) $`|G^\flat|^2\le Cu^\flat`$, and $`u^\flat`$ satisfies (3.2) with the index $`i`$.

(b) $`|U^\flat(\Gamma_q)|^2\le C\alpha^\varpi\Lambda_b m_q`$ on $`𝐑^n`$ for $`q\in𝔔`$; $`w_{r_b}*u^\flat\le C\alpha^\varpi\Lambda_b`$ and $`u^\flat\le\alpha^{5/2}`$ on $`𝐑^n`$; $`\int u^\flat\le C\alpha^{\varpi}\Lambda_b^{1-q'}E`$.

(c) $`w_{r_a}*u^\flat\ge\alpha^{2-𝗑^a-n\delta_1c_3-O(\eta)}`$ on $`𝒰''`$.

*Proof.* (a) Let $`z=z_1+\zeta`$ with $`z_1`$ in the spectrum of $`G_q^\omega`$ and $`\zeta`$ in the $`q`$-plank of size 1. Then $`|g(z)-q|\le Cr_b`$ and
```math
w(z)=w(z_1)+(e_i+2g(z_1))\cdot\zeta+\zeta^TB\zeta=w(z_1)+𝐧_q\cdot\zeta+2(g(z_1)-q)\cdot\zeta+\zeta^TB\zeta=O(r_b^2).
```
So on the spectrum of $`G^\flat`$ we have $`|g|\le\kappa+Cr_b\le2\kappa`$ and $`|w|\le Cr_b^2`$. The first claim follows as in [N, (3.2)]. The proof of [N, Lemma 3.4] uses only the identities (2.2) of [N] and gives $`\partial_iu^\flat=\mu\sum_\ell\partial_\ell H_\ell+r_b^2J`$ with $`|H_\ell|\le2u^\flat`$, $`|J|\le Cu^\flat`$.

(b) By (a) the spectrum of $`\Gamma_q^\omega`$ lies in a translate of a $`q`$-plank of size $`C`$. Let $`z_0`$ be a point of it. In the coordinates $`\tilde\zeta=𝖯_q^{-1}(z-z_0)`$ the functions $`g_\ell(z)`$ and $`w(z)/r_b^2`$ are polynomials of degree $`\le2`$; on this plank the derivatives of $`w/r_b^2`$ are bounded, and $`|g_\ell|\le2\kappa`$ with derivatives $`O(r_b)\le\kappa`$. So for fixed $`\omega`$ the multiplier with the indices $`W,v`$ can be replaced on the spectrum of $`\Gamma_q^\omega`$ by one with the kernel $`r_b^{n+1}k(𝖯_qy)`$ times a character ($`k`$ depends on $`\omega,W,v`$), where
```math
\int|k(y)|^2(1+|y|)^{2n}dy\le C(1+|v|)^{2n}(1+|W|)^{2n}(C\kappa/\mu)^{2|W|},
```
uniformly in $`\omega`$. By the Cauchy-Schwarz inequality with the weight $`(1+|𝖯_qy|)^{2n}`$ and integration in $`\omega`$, the square of the norm of the component of $`U^\flat(\Gamma_q)`$ with the indices $`W,v`$ is at each point at most $`C`$ times this bound times $`\sup|\Gamma_q|^2`$. Since $`\beta(v)=c(1+v^2)^{-n-1}`$ and $`\kappa\le c_1\mu`$, summation over $`W`$ and integration in $`v`$ give $`\sup|U^\flat(\Gamma_q)|^2\le C\sup|\Gamma_q|^2`$, and the first claim follows from Lemma 6.3(a). For fixed $`\omega`$ the spectra of the functions $`\Gamma_q^\omega`$ and $`\Gamma_{q'}^\omega`$ have a distance $`\ge C'r_b`$ if $`|q-q'|\ge C''r_b`$, because $`g`$ is a Lipschitz function of $`z`$. $`w_{r_b}`$ is dominated by a function $`CJ_{T_b}`$ with a Fourier transform supported in $`\{|\zeta|\le Cr_b\}`$ as in [N, 3.1] (with the exponent $`H_a`$). Hence $`w_{r_b}*u^\flat\le C\sum_qw_{r_b}'*|U^\flat(\Gamma_q)|^2`$ with $`\int w_{r_b}'\le C`$, and $`\le C\alpha^\varpi\Lambda_b\sum_qm_q`$. By (6.5), (6.3) $`u^\flat\le\#𝔔\sum_q|U^\flat(\Gamma_q)|^2\le\alpha^{𝖬^b+\varpi+2-𝗑^b+O(\eta)}\le\alpha^{5/2}`$. The last claim follows from Plancherel's theorem, the bounded overlap of the spectra and Lemma 6.3(a).

(c) Apply (5.2) with $`r=r_a`$ to $`G^\flat`$. If $`G^\flat_h\ne0`$, then $`|h-q|_\infty\le2r_a`$ for some active $`q`$; so there are at most $`\alpha^{𝖬^a+O(\eta)}`$ such $`h`$, and on $`𝒰''`$
```math
c\,\alpha^{2-2c_A}\le|G^\flat|^2\le\alpha^{𝖬^a+O(\eta)}\,W_{r_a}*|G^\flat|^2\le\alpha^{𝖬^a+O(\eta)}\,w_{r_a}*u^\flat .
```
Use (6.3). $`\square`$

**Lemma 6.5.** Let $`M=M_\iota`$, $`𝒟=𝒟_\iota`$ be one of the pieces of 3.5 for $`𝖭=\{1,..,n\}\setminus\{l\}`$, $`V=𝐑e_l`$, $`\varrho_0=\kappa_2`$. If $`c_\zeta`$ is small, depending on $`\delta`$, then for $`1\le\varrho\le2`$
```math
\sum_{R\inℛ_\varrho,\,t_b^{-1/2}\le R\le r_a}\int|M_R*u^\flat|^2dx\le\alpha^{-𝖬_{il}(r_a)+\kappa_c+2\varpi+O(\eta)}\,\Lambda_b^{2-q'}E .
```

*Proof.* We follow Section 5 of [N]. By (3.12) and [N, Lemma 2.5(c)], (5.1) of [N] holds for $`𝒟`$. Let $`𝔪=\sum_{q\in𝔔}m_q\delta_q`$ and $`𝔢=\sum_{q\in𝔔}\int|\Gamma_q|^2dx\;\delta_q`$. So $`𝔪(𝐑^n)\le C`$, and $`𝔢(𝐑^n)\le C\alpha^\varpi\Lambda_b^{1-q'}E`$ by Lemma 6.3(a). Let $`D\in𝒟`$. The direction $`D/|D|`$ or $`-D/|D|`$ differs from $`e_l`$ by at most $`\kappa_2`$, so (4.2a) gives
```math
𝔪(\{g:|D\cdot g-a|\le C_*r_a\})\le\beta:=C(C_*)\,\alpha^{-𝖬_{il}(r_a)}\qquad(a\in𝐑).\qquad(6.8)
```
Fix $`R\inℛ_\varrho`$, $`t_b^{-1/2}\le R\le r_a`$. As $`t_b^{-1/2}=c_\zeta^{-1/2}r_b`$, we may assume $`C_8r_b\le\delta R`$ for a given constant $`C_8`$. For $`h\in\delta R𝐙^n`$ let $`U_h^\flat=\chi(\frac{g(D)-h}{\delta R})U^\flat`$. Only the $`q\in𝔔`$ with $`|q-h|_\infty\le2\delta R`$ contribute to $`U^\flat_h`$; we call them the labels of $`h`$. $`M_R*u^\flat`$ is the sum of $`M_R*\langle U_h^\flat,U_{h'}^\flat\rangle`$ over the pairs $`(h,h')\in𝒫_R`$, defined as in [N, 5.2] by the spectra of these functions. For such pairs [N, (5.5)] holds for the labels $`y`$ of $`h`$ and $`y'`$ of $`h'`$, and each window occurs in at most $`C`$ pairs.

The construction of the colours, parents $`A`$, children $`A_\pm`$, numbers $`x_A`$, layers $`\omega`$ in [N, 5.3] uses only [N, (5.5)] and the measure $`𝔪`$; and Lemma 5.2 of [N] holds with the measures $`𝔪`$, $`𝔢`$ defined here, with $`r_+=r_a`$ and (6.8): for a fixed colour and layer the sum of $`𝔪(A)`$ over the $`A`$ at the scale $`R`$ which meet a slab $`\{|D\cdot g-a|\le C_*R\}`$ is $`\le C\min(\omega,\beta)`$, and over all scales $`\sum_A𝔢(A_-)\le C𝔢(𝐑^n)`$. If $`\zeta\in R𝒟`$ is a frequency of $`\langle U_h^\flat,U_{h'}^\flat\rangle`$ for a pair of $`A`$ and $`𝐧_A=e_i+2g_A`$, $`g_A\in A`$, then $`|𝐧_A\cdot\zeta|=|(2g_A-g-g')\cdot\zeta+w-w'|\le CR^2`$, since $`|w|,|w'|\le Cr_b^2\le R^2`$. So as in [N, 5.4] the contribution of the pairs assigned to $`A`$ is $`K_A*d_A`$, $`d_A=\sum\langle U_h^\flat,U^\flat_{h'}\rangle`$, and by the first lines of the proof of [N, Lemma 5.4] for each colour and layer and each $`R`$
```math
\int\Big|\sum_AK_A*d_A\Big|^2\le C\min(\omega,\beta)\sum_A𝔪(A)^{-1}\int|d_A|^2 .
```
In each pair of $`A`$ let $`h`$ be the window with labels in $`A_+`$ and $`h'`$ the one with labels in $`A_-`$. As $`\delta R\le r_a`$, $`h`$ has at most $`C\alpha^{\kappa_c}`$ labels by (6.5). So by Lemma 6.4(b) and [N, Lemma 2.2(b)]
```math
|U_h^\flat|^2\le C\alpha^{\kappa_c}\sum_{q\text{ label of }h}\sup|U^\flat(\Gamma_q)|^2\le C\alpha^{\kappa_c+\varpi}\Lambda_b\,𝔪(A),\qquad\int|U^\flat_{h'}|^2\le C𝔢(A_-),
```
the latter by Plancherel's theorem and the bounded overlap of the spectra of the $`\Gamma_q^\omega`$. Summing over the pairs, $`A`$ and $`R`$ we get for each colour and layer the bound $`C\min(\omega,\beta)\alpha^{\kappa_c+\varpi}\Lambda_b\,𝔢(𝐑^n)`$. The summation over the colours and layers, with the weights $`\min(1,\omega/\beta)^{1/2}`$ as in [N, 5.6], costs a factor $`C\log^2(2/\beta)=\alpha^{O(\eta)}`$. $`\square`$

Section 5.1 of `AUDIT-BEYOND-THE-ENERGY-EXPONENT-C.md` proves this lemma a second time, without tree, colours and layers. There $`2\kappa_c`$ stands in the place of $`\kappa_c`$, and this is enough for 6.4 [editor].

### 6.4 Proof of Proposition 6.2

We apply Proposition 3.3 in Case 1 with $`𝖭=\{1,\dots,n\}\setminus\{l\}`$, with the sets $`𝒰''\subset𝒰`$, the functions $`u_m=|U(G_m)|^2`$ for $`m\ne l,i`$ and $`u_i=u^\flat`$, the exponents $`𝖼^a=𝖼(r_a)`$, $`𝖼^b=𝖼(r_b)+\eta`$, $`x_m^a=𝗑_m(r_a)`$, $`x_m^b=𝗑_m(r_b)`$ for $`m\ne l,i`$, and
```math
x_i^a=𝗑^a+n\delta_1c_3+C\eta,\qquad x_i^b=𝗑^b-\varpi .
```
All of them are small. (3.7)-(3.9) follow from (4.5a)-(4.5d) and Lemma 6.4; for $`m\ne l,i`$ one has $`\int u_m^{q_1}\le CE`$ by interpolation between $`\int u_m\le CE`$ and (H).

*Condition (3.10).* We use Lemma 3.4 with $`\gamma_m=q'`$ for $`m\ne l,i`$ and $`\gamma_i=2`$. By [N, Proposition 5.1] (with $`q'`$, $`K'`$ in the place of $`q`$, $`K`$; the exponent enters there only through (2.3) of [N], which is replaced by (H)), by (4.2a) as in (6.8), and by Lemma 6.5 the sums over $`\iota,R`$ in Lemma 3.4 are bounded by $`\alpha^{𝗊_m+O(\eta)}E`$ with
```math
𝗊_m=-(q'-1)𝖬_{ml}(r_a)\ (m\ne l,i),\qquad𝗊_i=-𝖬_{il}(r_a)+\kappa_c+2\varpi+(2-q')(2-𝗑^b).
```
Consider a point $`(t,x)\inℬ_B^*\setminus𝒴_B`$ and let $`f_{m,B}(t,x)=\alpha^{-\kappa_m}`$. By Lemma 3.2(b) $`\kappa_m\le2n\eta`$. As $`\lambda_m=C\alpha^{2-x_m^b}`$, we have $`\Phi_B(\lambda_mf_{m,B})^{-\gamma_m}=C\alpha^{𝗉_m}`$ with $`𝗉_m=-w\sum_{j\ne l}\kappa_j+\gamma_m\kappa_m-\gamma_m(2-x_m^b)`$. Let $`j(t,x,B)`$ be the index $`m`$ for which $`𝗉_m+𝗊_m`$ is minimal. Then $`\sum_B\mathsf{Ev}_B\le\alpha^{𝗉+O(\eta)}E`$, where $`𝗉`$ is the supremum over the points of the minimum over $`m`$ of $`𝗉_m+𝗊_m`$. This minimum is at most the mean value over the $`n-1`$ indices $`m\ne l`$. In the mean value the terms with $`\kappa`$ are
```math
\sum_{m\ne l,i}\Big(\frac{q'}{n-1}-w\Big)\kappa_m+\Big(\frac2{n-1}-w\Big)\kappa_i\le O(\eta),
```
because the coefficients are positive: $`\frac{q'}{n-1}-w=\frac{\eta}{n-2}-\frac{\eta^4}{n-1}`$ and $`2(n-2)>n-1`$. The remaining terms are
```math
-2q'+\frac{q'}{n-1}\sum_{m\ne l}𝗑_m(r_b)-\frac{q'-1}{n-1}\sum_{m\ne l,i}𝖬_{ml}(r_a)-\frac1{n-1}𝖬_{il}(r_a)+\bar C(\kappa_c+\varpi).
```
By (4.5a) $`E\le\alpha^{2q_0+O(\eta)}|𝒰''|`$. So (3.10) follows if this expression plus $`2q_0`$ is at most $`w\sum_{m\ne l}(x_m^b-x_m^a)+𝖼^a-O(\eta)`$. As $`\frac{q_0}{n-1}=\frac1{n-2}`$, $`q_0-1=\frac1{n-2}`$, this means
```math
\frac{𝖷_l(r_a)}{n-2}-𝖼(r_a)\le\frac{1}{(n-1)(n-2)}\sum_{m\ne l}𝖬_{ml}(r_a)+\frac{2-q_0}{n-1}𝖬_{il}(r_a)-\bar C(\kappa_c+\varpi)-O(\eta).
```
The left side is $`\frac{𝖦_l(r_a)}{n-2}`$, and by Lemma 4.3(c) the right side is at least $`\big(\frac1{n-2}+\frac{2-q_0}{n-1}\big)𝖦_l(r_a)-\bar C(\kappa_c+\varpi)-O(\eta)`$. As $`𝖦_l(r_a)\ge\frac{c_3}{9n}`$, $`2-q_0\ge\frac12`$ and $`\kappa_c+\varpi\le \bar Cc_3/J`$, the inequality holds if $`J\ge J(n)`$.

*Conclusion.* (3.11) gives $`(n-2)(𝖼(r_b)-𝖼(r_a))\ge𝖷_l(r_b)-𝖷_l(r_a)-\varpi-n\delta_1c_3-O(\eta)`$, that is, $`𝖦_l(r_b)-𝖦_l(r_a)\le \bar C\delta_1c_3+O(\eta)`$. $`\square`$

### 6.5 All waves but one are almost extremal

Let $`r_*`$ be the closing scale of Proposition 6.1, closing for $`l`$; so $`𝖼(r_*)\le4c_3`$ and $`|𝗑_m(r_*)|\le4nc_3`$ for all $`m`$.

**Lemma 6.6.** There is $`C_6=C_6(n)`$ such that for all chosen scales $`r\le r_*`$ with $`𝖼(r)\le9`$ and all $`m\ne l`$ we have $`q'𝗑_m(r)\le𝖼(r)+C_6c_3`$.

*Proof.* Let $`T_a=r_*^{-2}`$, $`T_b=r^{-2}`$. If $`T_b<\alpha^{2\eta}T_a`$, then $`w_r\ge c(r/r_*)^nw_{r_*}`$ gives $`𝗑_m(r)\le𝗑_m(r_*)+O(\eta)`$, and the claim is trivial. Let $`T_b\ge\alpha^{2\eta}T_a`$ and $`y_m=\min(𝗑_m(r),9)`$. We apply Proposition 3.3 in Case 1 with $`𝖭=\{1,..,n\}\setminus\{l\}`$, the sets $`𝒰'\subset𝒰`$, the functions $`u_m=|U(G_m)|^2`$, $`x_m^a=𝗑_m(r_*)`$, $`x_m^b=y_m`$ $`(m\ne l)`$, $`𝖼^a=𝖼(r_*)`$, $`𝖼^b=𝖼(r)+\eta`$. Its hypotheses hold by (4.5a)-(4.5d) and (H). We use Lemma 3.4 with $`\gamma_m=q'`$ for all $`m\ne l`$. The computation in 6.4, now without the exceptional index $`i`$ (that is, $`𝗊_m=-(q'-1)𝖬_{ml}(r_*)`$ for all $`m\ne l`$), shows that (3.10) holds if
```math
\frac{𝖷_l(r_*)}{n-2}-𝖼(r_*)\le\frac1{(n-1)(n-2)}\sum_{m\ne l}𝖬_{ml}(r_*)-O(\eta).
```
This follows from (4.8), if $`\eta`$ is small compared with $`\delta_1c_3`$. So (3.11) gives
```math
𝖼(r)\ge\frac1{n-2}\sum_{m\ne l}y_m-\bar Cc_3 .
```
By Lemma 4.3(a) and $`𝖼(r)\le9`$, $`y_j\ge𝖼(r)/q'-O(\eta)`$ for all $`j`$. Hence for $`m\ne l`$
```math
y_m\le(n-2)𝖼(r)-(n-2)\frac{𝖼(r)}{q'}+\bar Cc_3=(n-2)\frac{q'-1}{q'}\,𝖼(r)+\bar Cc_3\le\frac{𝖼(r)}{q'}+\bar Cc_3,
```
because $`q'-1\le q_0-1=\frac1{n-2}`$. As $`𝖼(r)\le9`$ and $`q'\ge1+\frac1n`$, the right side is $`<9`$ if $`c_3`$ is small, so $`y_m=𝗑_m(r)`$. $`\square`$

*End of the proof of Theorem 4.1 for $`\bar n=n`$.* By (S1) there is $`i\ne l`$ with $`C_i=1`$. The scale $`r_*`$ is one of the scales $`r_{𝗍},\bar r_{𝗍}`$ with $`𝗍\le c_3<q_0/P_0`$, so $`r_*\ge r_{𝗍}`$ for $`𝗍=q_0/P_0`$. Moreover $`𝖼(r_*)\le4c_3`$, and (5.1) holds by Lemma 6.6. So Proposition 5.1 gives a contradiction. $`\square`$

## 7. Rank $`n-1`$

In this section $`\bar n=n-1`$. So $`F_1,\dots,F_{n-1}`$ is a system of rank $`n-1`$ with the constant $`b`$, $`𝐯=(C_1,\dots,C_{n-1},0)`$, $`V=𝐑e_n`$ and $`Be_n=e_n`$. The direction $`e_n`$ is good for none of the waves, and there is no lower bound for the spread of the labels in this direction, as Lemma 4.3(c) gives it for the rank $`n`$ [editor, B 8]. We show that the events in the direction $`e_n`$ are rare at the points where all $`n-1`$ waves have about the same size. This is the place where the rank is raised from $`n-1`$ to $`n`$ and where Theorem 4.1 for the rank $`n`$ is used. Then the flow of Section 3 with $`𝖭=\{1,\dots,n-1\}`$, started at the scale $`r_{max}`$, gives the hypothesis (5.1) of Proposition 5.1.

### 7.1 Events in the direction $`e_n`$

Let $`\varrho_1=b/8`$ and $`𝒟_\pm=\{D\in𝐑^n:|D\mp e_n|\le\varrho_1\}`$. As $`Be_n=e_n`$, $`\|B\|\le b^{-1}`$, we have for $`𝒟=𝒟_+`$ and for $`𝒟=𝒟_-`$
```math
|D|\le2,\qquad|D_n|\ge\tfrac12,\qquad D\cdot BD'\ge1-2\varrho_1-b^{-1}\varrho_1^2\ge\tfrac12\qquad(D,D'\in𝒟).\qquad(7.1)
```

**Proposition 7.1.** There are $`b^+\in(0,b]`$, $`c_V\in(0,\frac1{10})`$ and tolerances, which depend on $`n,b`$ only, with the following property. Let $`c_A^+`$ and $`𝒬^+`$ be the number $`c_A`$ and the set $`𝒬`$ in Theorem 4.1 for the rank $`n`$ and the constant $`b^+`$. Let $`q_0-c_V\le q'<q_0`$, $`K'\ge1`$, and suppose that (H) holds with the constant $`K'`$ for $`q'`$ and for all exponents in $`𝒬^+`$. Let $`G_1,\dots,G_{n-1}`$ be a system of rank $`n-1`$ with the constant $`b`$ and these (or smaller) tolerances, $`m(G_m)\le1`$, $`E=\sum E(G_m)`$, $`C_i=1`$, $`u_m=|U(G_m;\mu)|^2`$, $`\kappa\le c_1\mu`$. Let $`M`$ be a Schwartz function with $`\hat M\in C_c^\infty(𝒟_\pm)`$. Then for $`A\ge A_0`$ and $`\varrho\in[1,2)`$
```math
\sum_{R\inℛ_\varrho,\,R\ge s}\int_{\Omega_R}(W_R*u_i)^{q'-2}|M_R*u_i|^2dx\le A^{-c_V}E,\qquad\Omega_R=\Big\{x:\ W_R*u_i\le A^{2+c_V},\ \min_{m\le n-1}W_R*u_m\ge A^{2-c_V}\Big\}.
```
$`A_0`$ depends on $`n,b,q',K',M,H,\mu`$ and the tolerances only. The sum runs over $`R\ge s`$ only, as in [N, 5.1]; the set $`ℛ_\varrho`$ of Lemma 3.4 has no lower bound [editor, B 1].

The proof follows Section 6 of [N] with $`r=n-1`$; the difference is that all losses are now small powers of $`A`$, which are compensated by the factor $`A^{-c_A^+}`$ in Theorem 4.1. In 7.1 the constants $`C,c`$ may depend on everything on which $`A_0`$ may depend, and $`\bar C`$ on $`n`$ only. Let $`q^*=q'/(q'-1)`$. For small $`c_V`$ we have $`q'-1\ge\frac1n`$.

*Windows.* Let $`\delta`$ be a small power of 2, depending on $`n,b`$ only, which is chosen in Lemma 7.2 and is at most the number $`\delta_0`$ of [N, Proposition 5.1] for the balls $`𝒟_\pm`$ [editor, B 6]. For $`R\inℛ_\varrho`$, $`R\ge s`$, we use the windows $`h`$ of [N, 5.2] of size $`\delta R`$ for the wave $`U(G_i)`$, with the functions $`U_{h,𝖺}`$, $`U_h^\sharp`$, the numbers $`m_h,E_h`$ and the set $`𝒫_R`$ of pairs belonging to $`M`$. For $`k\in\{1,\dots,n-1\}\setminus\{i\}`$ let $`h_k`$ run over the windows of the same size for $`U(G_k)`$. Put
```math
V_h=m_h^{-1/2}|U_h^\sharp|,\qquad W_{h_k}^2=m_{h_k}^{-1}J_t*|U_{h_k}^\sharp|^2\quad(t=R^{-2}),
```
where $`J_t\approx W_R`$ is the function of [N, 3.1], whose Fourier transform is supported in $`\{|\zeta|\le CR\}`$. By (H) (see (5.2) in [N])
```math
\int V_h^{2q'}\le C\,\frac{E_h}{m_h},\qquad\int W_{h_k}^{2q'}\le C\,\frac{E_{h_k}}{m_{h_k}} .\qquad(7.2)
```

**Lemma 7.2.** There is $`b^+\in(0,b]`$ depending on $`n,b`$ only such that the following holds if $`\delta`$ and then $`\kappa,\varepsilon,\lambda`$ are small enough, depending on $`n,b`$ only, and if $`q'\ge q_0-\frac12c_A^+`$. Let $`(h,l)\in𝒫_R`$ or $`(l,h)\in𝒫_R`$, let $`h_k`$ $`(k\le n-1,k\ne i)`$ be windows at the same scale and $`y\in𝐑^n`$. Then for all $`𝗍\ge C`$
```math
\big|\big\{x:V_h(x-y)\ge𝗍,\ V_l(x-y)\ge𝗍,\ W_{h_k}(x)\ge𝗍\ \ \forall k\big\}\big|\le C\,𝗍^{-2q_0-c_A^+}\Big(\frac{E_h}{m_h}+\frac{E_l}{m_l}+\sum_k\frac{E_{h_k}}{m_{h_k}}\Big).
```

*Proof.* We use the constructions of [N, 6.4 and 6.5] for $`r=n-1`$. The assumption (6.2) of [N] is (7.1) here. There are a vector $`𝐧\in𝐑^n`$ (see [N, (6.9)]) and waves $`U_h^\flat,U_l^\flat`$ of index $`i`$ and $`U_{h_k}^\flat`$ of index $`k`$ with
```math
\sup_{0\le v\le1}|U_h^\sharp(x+v𝐧)|\le C|U_h^\flat(x)|,\qquad\sup_{0\le v\le1}|U_l^\sharp(x+v𝐧)|\le C|U_l^\flat(x)|,\qquad\int_0^1W_{h_k}^2(x+v𝐧)dv\le\frac C{m_{h_k}}|U_{h_k}^\flat(x)|^2,\qquad(7.3)
```
whose masses are $`\le Cm_h,Cm_l,Cm_{h_k}`$ and whose energies are $`\le CE_h,CE_l,CE_{h_k}`$ [N, 6.4, parts 2 and 3]. In [N, 6.5] it is shown: after one linear change of variables these $`n`$ functions (the first two translated by $`y`$) form a system of rank $`n`$ with a constant $`b^+`$, where $`U_l^\flat`$ gets the index $`n`$, and with prescribed tolerances, if $`\delta`$ and then $`\kappa,\varepsilon,\lambda`$ are small enough. The number $`b^+`$ depends only on $`n`$, $`b`$ and the constants in [N, (6.2)], which are absolute here by (7.1). (The exponent $`p`$ does not enter in [N, 6.5].) We take the tolerances of Theorem 4.1 for the rank $`n`$ and the constant $`b^+`$.

Let $`S`$ be the set in the lemma. For $`x\in𝐑^n`$ let $`V_h^\flat=(Cm_h)^{-1/2}|U_h^\flat|`$, $`V_l^\flat=(Cm_l)^{-1/2}|U_l^\flat|`$, $`W_k^\flat=(Cm_{h_k})^{-1/2}|U_{h_k}^\flat|`$, with $`C`$ so large that the masses of these functions are $`\le1`$. We have $`|S|=\int_0^1|S-v𝐧|dv=\int|\{v\in[0,1]:x+v𝐧\in S\}|dx`$. If $`x+v𝐧\in S`$ for some $`v\in[0,1]`$, then $`V_h^\flat(x-y)\ge c\,𝗍`$ and $`V_l^\flat(x-y)\ge c\,𝗍`$; and by (7.3) and Chebyshev's inequality the measure of the set of these $`v`$ is at most $`\min_k\min\big(1,C(W_k^\flat(x)/𝗍)^2\big)`$. So
```math
|S|\le C\sum_{j\ge0}4^{-j}|S_j|,\qquad S_j=\{x:V_h^\flat(x-y)\ge c\,𝗍,\ V_l^\flat(x-y)\ge c\,𝗍,\ W_k^\flat(x)\ge c\,2^{-j}𝗍\ \ \forall k\}.
```
If $`c\,2^{-j}\ge𝗍^{-c_A^+}`$, then Theorem 4.1 for the rank $`n`$ with $`\alpha=𝗍`$ gives $`|S_j|\le C\,𝗍^{-2q_0-c_A^+}(\dots)`$ with the bracket of the lemma; note that the change of variables multiplies measures and energies by the same factor. For the other $`j`$ we use $`|S_j|\le|\{V_h^\flat\ge c\,𝗍\}|\le C\,𝗍^{-2q'}E_h/m_h`$, which follows from (H). The sum of $`4^{-j}`$ over these $`j`$ is $`\le C\,𝗍^{-2c_A^+}`$, and $`2q'+2c_A^+\ge2q_0+c_A^+`$. $`\square`$

Section 5 of `AUDIT-BEYOND-THE-ENERGY-EXPONENT-B.md` contains a second derivation of this lemma, without the dyadic sum over $`j`$ [editor].

*Exponents.* Let $`\epsilon\in(0,1)`$ be small, depending on $`n`$ and $`c_A^+`$ only, and
```math
\varepsilon_5=\epsilon,\qquad\varepsilon_4=\epsilon^2,\qquad\varepsilon_3=\epsilon^3,\qquad c_V=\epsilon^4 .
```
So $`c_V\le\frac12c_A^+`$, and all these numbers depend on $`n,b`$ only. We take $`A\ge A_0`$, so that powers of $`\log A`$ and constants can be absorbed by $`A^{c_V/2}`$.

*Proof of Proposition 7.1.* We write $`P`$ for the parents of [N, 5.3] (which are called $`A`$ there), $`K_P,L_P`$ for the kernels of [N, 5.4], and put $`\Sigma_R=W_R*u_i`$. Section 5 of [N] applies to $`G_i`$ with $`\beta=1`$ and with the exponent $`q'`$ in the place of $`q`$, since the exponent enters there only through (2.3) of [N], which is replaced by (H).

*1. The retained pairs.* As in [N, 6.2] let $`h`$ be the window of a pair with labels in $`P_+`$ and $`l`$ the one with labels in $`P_-`$, $`X=m_lE_h/𝔪(P)`$. Let $`\omega_*=\alpha_1=Y^{-1}=A^{-\varepsilon_3}`$. By Lemma 5.4 and (5.7), (5.8) of [N] and the triangle inequality over the colours and layers (there are $`\le C\log A`$ layers $`\omega\ge\omega_*`$), the pairs in the layers $`\omega<\omega_*`$, the pairs with $`m_h\le\alpha_1𝔪(P)`$, and the pairs with $`E_l\ge YX`$ or $`X\ge YE_l`$ contribute to the left side of the proposition at most
```math
C\log^2A\;\big(\omega_*^{q'-1}+\alpha_1^{(q'-1)/q^*}+Y^{-1/q^*}+Y^{-1/q'}\big)E\le A^{-\varepsilon_3/(2n^2)}E\le A^{-2c_V}E .
```
Let $`𝒫_R'`$ be the set of the other pairs. As in [N, (6.4), (6.5)] we have for them
```math
\frac{E_l}{m_l}\le A^{\varepsilon_3}\frac{E_h}{m_h},\qquad\frac{m_l}{m_h}E_h\le A^{2\varepsilon_3}E_l,\qquad(7.4)
```
and with $`a_R=\sum_{𝒫_R'}m_l`$, $`e_R=\sum_{𝒫_R'}E_l`$, $`c_{hl}=\sqrt{m_hm_l}`$
```math
\sum_Ra_R\le C\log A,\qquad\sum_Re_R\le C\log A\;E,\qquad\sum_{𝒫_R'}c_{hl}\le C\sqrt{a_R}.\qquad(7.5)
```
The contribution of these pairs to $`M_R*u_i(x)`$ is a sum of integrals $`\int K_P(y)\langle U_h^\sharp,(U_l^\sharp)^{\tau_0}\rangle(x-y)dy`$ (or with $`h`$ and $`l`$ exchanged) over the pairs of $`𝒫_R'`$ and the shifts $`\tau_0`$. We split it into $`T^{(1)}_R+T^{(2)}_R+T^{(3)}_R`$ according to the values of $`V_h,V_l`$ at the point $`x-y`$:

(1) $`\max(V_h,V_l)>A^{1+\varepsilon_4}`$; (2) $`\max(V_h,V_l)\le A^{1+\varepsilon_4}`$ and $`V_hV_l\le A^{2-\varepsilon_5}`$; (3) $`\max(V_h,V_l)\le A^{1+\varepsilon_4}`$ and $`V_hV_l>A^{2-\varepsilon_5}`$. In the case (3) $`V_h,V_l\ge𝗍:=A^{1-2\varepsilon_5}`$.

On $`\Omega_R`$ we have $`\Sigma_R^{q'-2}\le A^{(q'-2)(2-c_V)}`$.

*2. The part (1).* By the Cauchy-Schwarz inequality, Lemma 5.3 and (5.3) of [N], on $`\Omega_R`$
```math
|T^{(1)}_R|^2\le C\,\Big(\sum_hW_R*|U_h^\sharp|^2\Big)\sum_{𝒫_R'}L_P*\big(|U_l^\sharp|^21_{\{\max(V_h,V_l)>A^{1+\varepsilon_4}\}}\big),\qquad\sum_hW_R*|U_h^\sharp|^2\le C\Sigma_R\le CA^{2+c_V}.
```
The indicator function is $`\le A^{-(2q'-2)(1+\varepsilon_4)}(V_h^{2q'-2}+V_l^{2q'-2})`$. By Hoelder's inequality, (7.2) and (7.4)
```math
\int V_h^{2q'-2}|U_l^\sharp|^2\le C\Big(\frac{E_h}{m_h}\Big)^{1/q^*}m_l^{1/q^*}E_l^{1/q'}=C\Big(\frac{m_l}{m_h}E_h\Big)^{1/q^*}E_l^{1/q'}\le CA^{2\varepsilon_3}E_l,\qquad\int V_l^{2q'-2}|U_l^\sharp|^2\le CE_l .
```
So by (7.5) $`\sum_R\int_{\Omega_R}\Sigma_R^{q'-2}|T_R^{(1)}|^2\le C\log A\;A^{𝖾}E`$ with
```math
𝖾=(q'-2)(2-c_V)+2+c_V-(2q'-2)(1+\varepsilon_4)+2\varepsilon_3=(3-q')c_V+2\varepsilon_3-(2q'-2)\varepsilon_4\le-\tfrac1n\varepsilon_4 .
```

*3. The part (2).* As $`\|L_P\|_1\le C`$, $`|T_R^{(2)}|\le CA^{2-\varepsilon_5}\sum_{𝒫_R'}c_{hl}\le CA^{2-\varepsilon_5}\sqrt{a_R}`$. By (H), $`|\Omega_R|\le A^{-(2-c_V)q'}\int(W_R*u_i)^{q'}\le CA^{-(2-c_V)q'}E`$. As $`(q'-2)(2-c_V)+4-(2-c_V)q'=2c_V`$, (7.5) gives
```math
\sum_R\int_{\Omega_R}\Sigma_R^{q'-2}|T_R^{(2)}|^2\le C\log A\;A^{2c_V-2\varepsilon_5}E .
```

*4. Exceptional points.* For $`k\ne i`$ and each $`\omega`$ the convolution with $`J_t`$ couples each $`(h_k,𝖺)`$ with at most $`C`$ others. So $`W_R*u_k\le CJ_t*u_k\le C\sum_{h_k}m_{h_k}W_{h_k}^2`$, and on $`\Omega_R`$ this sum is $`\ge c\,A^{2-c_V}`$. Let $`\mathrm{Exc}_R`$ be the set of the $`x\in\Omega_R`$ such that for some $`k`$ the terms with $`W_{h_k}(x)>A^{1+\varepsilon_5}`$ contribute at least half of $`\sum_{h_k}m_{h_k}W_{h_k}^2(x)`$. By (7.2)
```math
|\mathrm{Exc}_R|\le CA^{-(2-c_V)}A^{-(2q'-2)(1+\varepsilon_5)}\sum_{k,h_k}m_{h_k}\int W_{h_k}^{2q'}\le CA^{-2q'+c_V-(2q'-2)\varepsilon_5}E .
```
As $`|T_R^{(3)}|\le CA^{2+2\varepsilon_4}\sqrt{a_R}`$, we get
```math
\sum_R\int_{\mathrm{Exc}_R}\Sigma_R^{q'-2}|T_R^{(3)}|^2\le C\log A\;A^{(3-q')c_V+4\varepsilon_4-(2q'-2)\varepsilon_5}E\le A^{-\varepsilon_5/n}E .
```

*5. The main part.* Let $`x\in\Omega_R\setminus\mathrm{Exc}_R`$. As $`\sum_{h_k}m_{h_k}\le C`$, the terms with $`W_{h_k}(x)\le cA^{1-c_V/2}`$ are negligible, if $`c`$ is small. So for each $`k\ne i`$ the terms with $`𝗍\le W_{h_k}(x)\le A^{1+\varepsilon_5}`$ have a sum $`\ge cA^{2-c_V}`$, and
```math
1\le CA^{c_V+2\varepsilon_5}\sum_{h_k}m_{h_k}1_{\{W_{h_k}(x)\ge𝗍\}} .
```
By the Cauchy-Schwarz inequality and (7.5), $`|T_R^{(3)}(x)|^2\le C\sqrt{a_R}\,A^{4+4\varepsilon_4}\sum_{𝒫_R'}c_{hl}\int L_P(y)1_{\{V_h\ge𝗍,V_l\ge𝗍\}}(x-y)dy`$. We multiply this by the $`n-2`$ inequalities above and use Lemma 7.2 for each $`y`$. As $`\sum_{h_k}m_{h_k}\le C`$, $`\sum_{h_k}E_{h_k}\le CE`$, we get
```math
\int_{\Omega_R\setminus\mathrm{Exc}_R}\Sigma_R^{q'-2}|T_R^{(3)}|^2\le A^{(q'-2)(2-c_V)+4+\bar C\epsilon}\;𝗍^{-2q_0-c_A^+}\sqrt{a_R}\sum_{𝒫_R'}c_{hl}\Big(\frac{E_h}{m_h}+\frac{E_l}{m_l}+E\Big).
```
By (7.4), $`c_{hl}\frac{E_h}{m_h}=\big(\frac{m_l}{m_h}E_h\big)^{1/2}E_h^{1/2}\le A^{\varepsilon_3}(E_hE_l)^{1/2}`$ and $`c_{hl}\frac{E_l}{m_l}=\big(\frac{m_h}{m_l}E_l\big)^{1/2}E_l^{1/2}\le A^{\varepsilon_3}(E_hE_l)^{1/2}`$. Each window occurs in at most $`C`$ pairs, so $`\sum_{𝒫_R'}(E_hE_l)^{1/2}\le C(Ee_R)^{1/2}`$. The sum over $`R`$ of $`\sqrt{a_R}\big((Ee_R)^{1/2}+\sqrt{a_R}E\big)`$ is $`\le C\log A\;E`$ by (7.5). The exponent of $`A`$ is at most
```math
2q'-2q_0-c_A^++\bar C\epsilon\le-\tfrac12c_A^+,
```
if $`\epsilon`$ is small compared with $`c_A^+`$. All the bounds in 1-5 are $`\le A^{-\frac32c_V}E`$ for small $`\epsilon`$ and $`A\ge A_0`$. This proves the proposition. $`\square`$

Section 5 of `AUDIT-BEYOND-THE-ENERGY-EXPONENT-B.md` contains a second derivation of step 5, without the Cauchy-Schwarz inequality with the weights $`c_{hl}`$ [editor].

### 7.2 All waves are almost extremal at all scales

Now consider the situation of Section 4 for $`\bar n=n-1`$: the inequality of Theorem 4.1 fails for the system $`F_1,\dots,F_{n-1}`$ and a number $`\alpha\ge\alpha_0`$. The parameters are chosen as in 4.1, where
```math
\xi=\frac{c_V}{100n},\qquad\varepsilon_w=\min\Big(\frac\xi{4n},\frac{c_3}{\bar C},\varepsilon_w(n)\Big)\qquad(7.6)
```
with a large $`\bar C`$ ($`\bar C=2(n+3)`$ is enough [editor, B 6]), $`c_V`$ is the number of Proposition 7.1, and $`\eta`$ is small compared with $`\varepsilon_w`$. By (S1) there is $`i\le n-1`$ with $`C_i=1`$; we fix it.

**Proposition 7.3.** For each chosen scale $`r`$ with $`𝖼(r)\le q_0+\frac1{10}`$ and each $`m\le n-1`$ we have $`q'𝗑_m(r)\le𝖼(r)+c_3`$.

*Proof.* Let $`r_a=r_{max}`$, $`T_a=r_{max}^{-2}\in[1,4)`$ and $`r_b=r`$, $`T_b=r^{-2}`$. By (4.5b) and [N, Lemma 3.5(a)], $`w_{r_{max}}*|U(G_m)|^2\ge c|G_m|^2\ge c\,\alpha^{2-2c_A}`$ on $`𝒰_2`$. So $`𝗑_m(r_{max})=O(\eta)`$. If $`T_b<\alpha^{2\eta}T_a`$, then $`w_r\ge c(r/r_{max})^nw_{r_{max}}`$ gives $`𝗑_m(r)=O(\eta)`$, and the claim is trivial because $`𝖼(r)\ge-O(\eta)`$. Let $`T_b\ge\alpha^{2\eta}T_a`$.

We apply Proposition 3.3 in Case 1 with $`𝖭=\{1,\dots,n-1\}`$, $`V=𝐑e_n`$, the sets $`𝒰'\subset𝒰`$, the functions $`u_m=|U(G_m)|^2`$, and
```math
x_m^a=C\eta,\qquad𝖼^a=0,\qquad x_m^b=y_m:=\min(𝗑_m(r),\tfrac32),\qquad𝖼^b=𝖼(r)+\eta .
```
(3.7)-(3.9) follow from (4.5a)-(4.5d); as in 6.4 $`\int u_m^{q_1}\le CE`$ by interpolation. $`\lambda_m=C\alpha^{2-y_m}`$.

*The events.* Consider $`(t,x,B)`$ with $`(t,x)\inℬ_B^*\setminus𝒴_B`$, $`T_a\le t\le t_b`$; $`R=t^{-1/2}`$. Define $`k_m`$ by $`\lambda_mf_{m,B}(t,x)=\alpha^{2-k_m}`$, and let $`k_{min}`$, $`k_{max}`$ be the smallest and the largest of these $`n-1`$ numbers. By Lemma 3.2(b), $`f_{m,B}\ge\alpha^{-2n\eta}`$, so $`k_m\le y_m+O(\eta)\le\frac32+O(\eta)`$. As $`f_{m,B}=\lambda_m^{-1}\alpha^{2-k_m}`$, we have for each $`j`$
```math
\Phi_B(t,x)\,(\lambda_jf_{j,B}(t,x))^{-q'}\le C\alpha^{w\sum_my_m-2q'+𝗁_j},\qquad𝗁_j=q'k_j-w\sum_{m\le n-1}k_m .\qquad(7.7)
```
Recall $`(n-1)w=(1-\varepsilon_w)q_0`$, so $`q'-(n-1)w=\varepsilon_wq_0-\eta^4\in[\varepsilon_w,\frac32\varepsilon_w]`$, and $`w\ge\frac1n`$. We choose $`j(t,x,B)`$ as follows.

(A) If $`k_{max}-k_{min}\ge\xi`$ or $`k_{min}\le-1`$, let $`j(t,x,B)`$ be an index with $`k_j=k_{min}`$. Then
```math
𝗁_j\le(q'-(n-1)w)k_{min}-w(k_{max}-k_{min})\le-\varepsilon_w .
```
Indeed, if $`k_{min}\le-1`$, the first term is $`\le-\varepsilon_w`$; otherwise it is $`\le3\varepsilon_w`$ and the second one is $`\le-\frac\xi n\le-4\varepsilon_w`$.

(B) If $`k_{max}-k_{min}<\xi`$ and $`k_{min}>-1`$, let $`j(t,x,B)=i`$. Then $`𝗁_i\le(q'-(n-1)w)k_i+(n-1)w\,\xi\le3\varepsilon_w+\frac32\xi`$.

We estimate the parts of $`\sum_B\mathsf{Ev}_B`$ which belong to the different cases by (3.13) with $`\gamma_j=q'`$.

*The cost of (A).* By [N, Proposition 5.1] with $`\beta=1`$ (the condition (5.1) of [N] holds for the balls $`𝒟_\iota`$ by (3.12) and (7.1)) the part of $`\sum_B\mathsf{Ev}_B`$ which belongs to the points (A) is at most $`C\alpha^{w\sum y_m-2q'-\varepsilon_w}E\le\alpha^{w\sum y_m-\varepsilon_w+O(\eta)}|𝒰'|`$.

*The cost of (B), if $`h_B(x)\le\alpha^{-c_V/7}`$.* Here $`h_B^{q'}\le\alpha^{-(q'-1)c_V/7}h_B`$, so the sum over $`B`$ in (3.13) is at most $`C\alpha^{-(q'-1)c_V/7}`$. As $`q'-1\ge\frac1n`$, we get as before the bound $`\alpha^{w\sum y_m+3\varepsilon_w+\frac32\xi-c_V/(7n)+O(\eta)}|𝒰'|\le\alpha^{w\sum y_m-\varepsilon_w}|𝒰'|`$.

*The cost of (B), if $`h_B(x)\ge\alpha^{-c_V/7}`$.* Let $`k\in\xi𝐙`$ with $`k\le k_i<k+\xi`$, and $`A=\alpha^{1-k/2}`$. As $`-1-\xi<k\le\frac32+O(\eta)`$, there are only $`C`$ possible values of $`k`$, and $`\alpha^{1/5}\le A\le\alpha^2`$. By (3.5)
```math
W_R*u_i(x)\le C\alpha^{c_V/7}\alpha^{2-k_i}\le C\alpha^{c_V/7}A^2\le CA^{2+\frac57c_V}.
```
As $`h_B\le1`$ and $`𝗄_t\le CW_R`$, we have for all $`m\le n-1`$, since $`k_m\le k_i+\xi\le k+2\xi`$,
```math
W_R*u_m(x)\ge c\,\lambda_mf_{m,B}(t,x)=c\,\alpha^{2-k_m}\ge cA^2\alpha^{-2\xi}\ge cA^{2-10\xi}\ge cA^{2-\frac1{10}c_V}.
```
Let $`M_\iota`$, $`𝒟_\iota`$ be one of the pieces of 3.5, where we take $`\varrho_0=\frac12\varrho_1=\frac b{16}`$ in (3.12) and the balls so small that $`\big||D_V|-d_\iota\big|\le\frac18\varrho_1d_\iota`$ on $`𝒟_\iota`$ with a number $`d_\iota\in[c_{ℒ},C_{ℒ}]`$. Then $`d_\iota^{-1}𝒟_\iota\subset𝒟_+`$ or $`\subset𝒟_-`$. Let $`\tilde R=d_\iota R`$ and $`\tilde M(y)=d_\iota^{-n}M_\iota(y/d_\iota)`$. So $`(M_\iota)_R=\tilde M_{\tilde R}`$, the Fourier transform of $`\tilde M`$ is supported in $`𝒟_\pm`$, and $`C^{-1}W_R\le W_{\tilde R}\le CW_R`$. If $`c_\zeta\le c_{ℒ}^2`$, then $`\tilde R\ge s`$ for $`R\ge t_b^{-1/2}=c_\zeta^{-1/2}r`$. The point $`x`$ lies in the set $`\Omega_{\tilde R}`$ of Proposition 7.1, for this $`A`$ and the functions $`u_m`$. When $`R`$ runs over a set $`ℛ_\varrho`$, then $`\tilde R`$ runs over a subset of a set $`ℛ_{\varrho'}`$. So in (3.13), for the class of these $`(t,x,B)`$ with a given $`k`$, the integral in $`x`$ extends only over $`\Omega_{\tilde R}`$, and by Proposition 7.1 and (7.7) the cost of these points is at most
```math
C\sum_kA^{-c_V}\,\alpha^{w\sum y_m-2q'+3\varepsilon_w+\frac32\xi}E\le\alpha^{w\sum y_m-\frac15c_V+3\varepsilon_w+\frac32\xi+O(\eta)}|𝒰'|\le\alpha^{w\sum y_m-\varepsilon_w}|𝒰'| .
```

*Conclusion.* As $`x_m^a=C\eta`$, $`𝖼^a=0`$ and $`\eta`$ is small compared with $`\varepsilon_w`$, (3.10) holds, and (3.11) gives $`𝖼(r)\ge w\sum_my_m-O(\eta)`$. As $`w=\frac{1-\varepsilon_w}{n-2}`$,
```math
(n-2)\,𝖼(r)\ge\sum_{m\le n-1}y_m-\bar C\varepsilon_w .
```
By Lemma 4.3(a) $`𝗑_j(r)\ge\frac{𝖼(r)}{q'}-O(\eta)`$ for all $`j`$, and $`\frac{𝖼(r)}{q'}\le\frac54`$ for $`𝖼(r)\le q_0+\frac1{10}`$; so $`y_j\ge\frac{𝖼(r)}{q'}-O(\eta)`$. Therefore for each $`m\le n-1`$
```math
y_m\le(n-2)\Big(1-\frac1{q'}\Big)𝖼(r)+\bar C\varepsilon_w\le\frac{𝖼(r)}{q'}+\bar C\varepsilon_w,
```
because $`(n-2)(q'-1)\le(n-2)(q_0-1)=1`$. The right side is $`<\frac32`$, so $`y_m=𝗑_m(r)`$, and the claim follows from (7.6). $`\square`$

*End of the proof of Theorem 4.1 for $`\bar n=n-1`$.* We apply Proposition 5.1 with $`r_*=r_{max}`$ and the index $`i`$. We have $`𝖼(r_{max})=O(\eta)\le4c_3`$, and (5.1) is Proposition 7.3. So the assumption that the inequality of Theorem 4.1 fails leads to a contradiction. $`\square`$

*Remark.* In this proof the gain in the case (B) comes from the inequality for $`n`$ transversal waves. So a gain at the rank $`n`$ beyond the exponent $`2q_0`$ is transferred to the rank $`n-1`$, although the heat flow alone does not control the product of $`n-1`$ transversal waves beyond this exponent.

## 8. What this does and does not settle

**Settled, if this proof and the proof of [N, Theorem 1] are correct.** For every $`n\ge4`$ the $`\ell^2`$ decoupling inequality (3) of Bourgain and Demeter (arXiv:1403.5335v3) for the paraboloid in $`𝐑^n`$ holds without the factor $`\delta^{-\varepsilon}`$ in a range $`2\le p<\frac{2(n-1)}{n-2}+\varepsilon_n`$ with some $`\varepsilon_n>0`$, which depends on $`n`$ only. In particular, for $`n=4`$ it holds for some $`p>3`$.

**Not settled.**

* *The rest of the range,* $`\frac{2(n-1)}{n-2}+\varepsilon_n\le p<\frac{2(n+1)}{n-1}`$. For $`n\ge4`$ the rest of the subcritical range is not treated here [editor, B 4]; it is contained in the later preprint of Z. Wan and K. Yang, see the first lines of [Part 1](NOTE-BEYOND-THE-ENERGY-EXPONENT.md). With the loss $`\exp(C(\log(3+\log\frac1\delta))^C)`$ in place of a constant the inequality is proved in `NOTE-SMALL-LOSS-WHOLE-RANGE.md`: for $`n=4,5,6`$ and all $`p<\frac{2(n+1)}{n-1}`$, for $`n\ge7`$ in a part of this range [editor, B 7].
* *The size of $`\varepsilon_n`$.* No value is given. $`\varepsilon_n`$ is the minimum of the number $`c_A`$ of Theorem 4.1 for the rank $`n-1`$ and of $`2(q_n^+-q_0)`$; $`c_A`$ is $`\eta^4`$ for a number $`\eta`$ at the end of a chain of small parameters, and one member of this chain ($`b_{n-1}`$) comes from a compactness argument (Proposition 2.2).
* *Limits of the method.* The gain comes from many small improvements. Roughly speaking, each of them uses that a finite system of linear inequalities between the exponents $`𝖼,𝗑_m,𝖬_{m,D}`$ has no solution at $`q=q_0`$; the proof also uses monotone classes and the order of the scales. For $`n=4`$ the focusing example of [N, Section 8], $`𝗑_m=3\tau`$, $`𝖼=4\tau`$, $`𝖬_{ml}=\tau`$ at every scale, satisfies all inequalities of Lemma 4.3 with $`q`$ in the place of $`q'`$. No scale of it is closing, for $`q>\frac32`$ the flow of a single wave (Section 5) cannot be started at it, and for $`q\ge1.591`$ neither can the flow of 6.4 with one pruned wave (with the weights $`\frac13`$ of 6.4: for $`q\ge\frac{11}7`$). So these inequalities alone do not lead to the critical exponent. This says nothing about the truth of the decoupling inequality. [editor, B 5; the program is `section8_lp_remark.py` in `checks-beyond-energy-exponent/audit-b`]
* *The critical exponent* $`p=\frac{2(n+1)}{n-1}`$ and the size and growth of the constants. Other surfaces than the paraboloid.

**Dependence on other work.** Theorem 1 of [N] is used in Lemma 2.1 for finitely many exponents $`2q'<\frac{2(n-1)}{n-2}`$; these exponents are used only inside the proof and are very close to $`\frac{2(n-1)}{n-2}`$. The other quotations of [N] are listed in Section 1. If an error were found in [N], the present proof would have to be checked again. Apart from [N] only standard facts are used (Plancherel's theorem, the maximal theorem, Young's and Minkowski's inequalities, Gaussian variables). No result with a loss is used.

### The order of the constants

*Rank $`n`$, constant $`b`$.* $`n,b\to\kappa_1`$, the nets $`𝔇_m`$, $`d_0`$, $`P_0`$; $`n\to J,\delta_1,C_6`$; then $`A_6`$ and $`C_7`$; then $`c_3`$; then $`\eta`$ (and $`c_8,\varepsilon_I,c_A,q',N_0`$, which are functions of $`\eta,n`$); then $`H_a,\zeta,G_0,N_1,H`$; then the list $`ℒ`$ [editor, A 2, C 7]; then $`\mu_*,\kappa_2`$; then $`L`$; then $`\mu`$; then $`\delta`$, $`c_\zeta`$; then the tolerances. All these numbers depend on $`n,b`$ only. At the end $`\alpha_0`$, which depends also on $`K'`$.

*Rank $`n-1`$, constant $`b`$.* First $`b^+`$ (Lemma 7.2), the constants of Theorem 4.1 for the rank $`n`$ and $`b^+`$, in particular $`c_A^+`$, $`𝒬^+`$ and the tolerances; then $`\epsilon`$, $`c_V`$ and the tolerances of Proposition 7.1. Independently of this $`\kappa_1`$, the nets, $`d_0,P_0,A_6,C_7,c_3`$. Then $`\xi,\varepsilon_w`$ by (7.6), then $`\eta`$, and then as above (without $`\mu_*,\kappa_2,\delta_1`$; for $`J`$, which occurs in (4.4) and in $`J_0`$, take $`J=2`$ [editor, B 6]).

*Theorem 2.* $`b_1,\dots,b_{n-1}`$ depend on $`n`$ only (Proposition 2.2), so $`\varepsilon_n`$ depends on $`n`$ only. After that $`p,L,A_0`$ are given; the tolerances of the ranks $`n-1,\dots,1`$; $`\Lambda`$; $`K'`$ (Lemma 2.1, independent of $`\Lambda`$); $`\alpha_0`$; the numbers $`\tau`$ and $`A'`$.

### Why no scale is lost

Sums over scales $`R`$ occur only in the energy inequality [N, Corollary 4.8] and in the square function estimates ([N, Proposition 5.1], Lemma 6.5, Proposition 7.1), where the tree lemma [N, Lemma 5.2] makes them convergent by mass and energy. The number of blocks of scales is at most $`C\alpha^{\varepsilon_I}`$ and is controlled by the mass, not by the number of scales; the number of the chosen scales in Section 4 depends on $`n`$ and $`b`$ only. The final sum is over dyadic levels $`\alpha`$ (Proposition 2.3) and converges because of the factor $`\alpha^{-c_A}`$ and $`p<2q_0+c_A`$. The number $`\log\frac1\rho`$ does not occur.

### What is due to others

The credits of [N, Section 8] apply. There it is said in detail what is due to Kailong Yang and Z. Wang (the systems of rank $`r`$, the numbers $`M_r`$ and the recursion, the windows, the tree with five grids and its layers, the truncations, the averages along a line), that the norm $`\|\cdot\|_*`$ is from an earlier paper of this collection, and that the first proof of [N, Theorem 1] is in `NOTE-ALL-DIMENSIONS.md` [editor, B 7]. In short: the restricted inequality with a sup-norm mass and an $`L^2`$ energy (Guth, Maldague and Wang, arXiv:2009.07953v1; J. Du, arXiv:2612.14426v1, both for $`n=2`$), the monotonicity of averages of products under the heat flow (Bennett, Carbery and Tao, arXiv:math/0509262v1; Bennett, Carbery, Christ and Tao, arXiv:math/0505065v5), the recursion over the number of transversal waves, the energy $`\Phi D^2`$, its detection and the tree of label cubes (Z. Wang, *Hexagon* 2612.09439v2, after Kailong Yang, arXiv:2612.31158v1, for exponential sums on tori). To prune a wave by its height is an idea of Guth, Maldague and Wang (loc. cit., Section 2, there at every scale), used again by Du (loc. cit., Section 2), both for the parabola; the pruning in 6.2 is a variant of it at one scale for one of $`n`$ transversal waves [editor, B 7]. All sources of December 2026 are preprints without peer review.

### What is new here, as far as I know

(i) Theorem 2: for $`n\ge4`$ and exponents slightly above $`\frac{2(n-1)}{n-2}`$. (ii) Theorem 4.1: at the exponent $`\frac{2(n-1)}{n-2}`$, where the energy method for $`n-1`$ transversal waves stops, the level sets of $`n-1`$ (and of $`n`$) transversal waves are smaller by a power of the height than predicted. (iii) The localised flow (Proposition 3.1, Proposition 3.3) with the absorption lemma (Lemma 3.2). (iv) The bound for the number of scales across which a single almost extremal wave can lose density (Section 5). (v) The flow with a wave pruned by height and crowding (Lemmas 6.3-6.5). (vi) The transfer of a power gain from $`n`$ to $`n-1`$ waves (Proposition 7.1) together with the choice of the charged wave in Proposition 7.3.

---

First part: [`NOTE-BEYOND-THE-ENERGY-EXPONENT.md`](NOTE-BEYOND-THE-ENERGY-EXPONENT.md).
