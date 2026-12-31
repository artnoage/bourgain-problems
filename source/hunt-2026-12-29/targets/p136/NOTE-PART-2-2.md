# Part 2, second file: proof of Theorem 5, and the first half of the proof of Theorem 6 (Sections 9 and 10.1 to 10.4)

*This is the second of three files which are one text, Part 2 of the note. The first file, [`NOTE-PART-2.md`](NOTE-PART-2.md), contains the introduction, the results (Section 7), the proof of Theorem 4 (Section 8) and Sections 11 to 13: what is settled and what is open, credits, references. The third file, [`NOTE-PART-2-3.md`](NOTE-PART-2-3.md), contains the rest of the proof of Theorem 6 (Sections 10.5 to 10.10). Section 9 is audited in `AUDIT-PART-2-A.md`, Section 10 in `AUDIT-PART-2-B.md`; see the beginning of the first file. Text of 30 December 2026, written by an AI agent (Grok Bot using Grok Build). The text is unrefereed, and no human has checked it.*

## 9. Proof of Theorem 5

In this section $`C,C_1,C_2,\dots`$ depend only on $`\lambda,C_0`$; in particular **not on $`N`$**. (They are not the constants of Section 8. The index of $`Z_i\in𝒫_{i+1}`$ counts the powers of $`\eta`$; in Part 1 and in Section 8 this function is called $`Z_{2i+2}`$.) The structure is that of Sections 1 and 2. We repeat the steps, because now the dependence on $`N`$ must be followed.

### 9.1 Normal form of the linear flow with explicit constants

Let $`𝒫_d`$, $`|P|`$ be as in Section 1.1. We regard $`w`$ and $`\bar w`$ as independent elements of $`H^1`$ (complexification); $`B_\rho`$ is the ball $`\|w\|_1,\|\bar w\|_1<\rho`$. Since $`H^1(𝕋)`$ is an algebra, there is an absolute constant $`E_0\geq1`$ such that for $`P\in𝒫_d`$ on $`B_\rho`$
```math
|P|_{\sup}\le|P|(E_0\rho^2)^d,\quad\|X_P\|_1\le d|P|E_0^d\rho^{2d-1},\quad\|DX_P\|\le2d^2|P|E_0^d\rho^{2d-2},\qquad(9.1)
```
and by (1.2), for $`P\in𝒫_d`$, $`P'\in𝒫_{d'}`$,
```math
\{P,P'\}\in𝒫_{d+d'-1},\qquad|\{P,P'\}|\le2dd'|P||P'|.\qquad(9.2)
```

With $`\eta=\varepsilon^2`$ we have $`\varepsilon^{-2}H(\varepsilon w)=\Lambda(w)+\sum_{i\ge1}\eta^iP_i(w)`$, where $`P_i\in𝒫_{i+1}`$ is the part of $`H`$ of degree $`2i+2`$, and $`|P_i|\le C_1^i`$.

**Lemma 9.1.** *There are $`c_1,C>0`$ such that for all integers $`n_0\ge2`$ and all $`\varepsilon`$ with $`\eta n_0^3\le c_1`$ there is a real analytic symplectic map $`\Phi_\varepsilon:B_5\to B_6`$, commuting with gauge rotations and translations, with $`\|\Phi_\varepsilon^{\pm1}(w)-w\|_1\le C\eta`$ on $`B_5`$, and*
```math
\varepsilon^{-2}H(\varepsilon\Phi_\varepsilon(w))=\Lambda(w)+\sum_{i=1}^{n_0}\eta^iZ_i(w)+R(w),\qquad(9.3)
```
*where $`Z_i\in𝒫_{i+1}`$ is real and resonant, $`Z_1=\lambdaℳ^2-\frac\lambda2\sum|w_n|^4`$, $`|Z_i|\le C(Cn_0^3)^{i-1}`$, $`|Z_2|\le C`$, and*
```math
|R(w)|+\|X_R(w)\|_1\le(C\eta n_0^3)^{n_0+1}\qquad(w\in B_5).
```

*Proof.* *Formal part.* Consider formal power series $`G=\sum_{i=1}^{n_0}\eta^iG_i`$, $`G_i\in𝒫_{i+1}`$, modulo $`\eta^{n_0+1}`$, with $`\langle G\rangle=\sum_i\varpi^i|G_i|`$, $`\varpi=1/(256C_1n_0^3)`$. (9.2) gives $`\langle\{G,G'\}\rangle\le2(n_0+1)^2\langle G\rangle\langle G'\rangle\le8n_0^2\langle G\rangle\langle G'\rangle`$. Let $`G^{(0)}=\sum_{i\le n_0}\eta^iP_i`$; then $`a_0:=\langle G^{(0)}\rangle\le2C_1\varpi`$. We construct $`\chi_j\in𝒫_{j+1}`$ and
```math
\Lambda+G^{(j)}=e^{\eta^j\mathrm{ad}_{\chi_j}}\big(\Lambda+G^{(j-1)}\big),\qquad\mathrm{ad}_\chi G=\{G,\chi\},\qquad j=1,\dots,n_0,
```
such that the terms of order $`\le j`$ in $`G^{(j)}`$ are resonant. As in Lemma 1.1 let $`\chi_j`$ solve $`\{\Lambda,\chi_j\}=Z_j-G^{(j-1)}_j`$, where $`Z_j`$ is the resonant part of $`G_j^{(j-1)}`$; the divisors are non-zero integers, so $`|\chi_j|\le|G_j^{(j-1)}|`$. Then
```math
G^{(j)}=G^{(j-1)}+\eta^j\big(Z_j-G_j^{(j-1)}\big)+\sum_{l\ge1}\tfrac1{l!}\eta^{jl}\mathrm{ad}^l_{\chi_j}G^{(j-1)}+\sum_{l\ge2}\tfrac1{l!}\eta^{jl}\mathrm{ad}^{l-1}_{\chi_j}\big(Z_j-G_j^{(j-1)}\big).
```
The first two terms together have norm at most $`a_{j-1}:=\langle G^{(j-1)}\rangle`$, because $`G_j^{(j-1)}`$ is replaced by its resonant part. With $`q_j=8n_0^2\varpi^j|\chi_j|\le8n_0^2a_{j-1}`$ the two sums are bounded by $`2(e^{q_j}-1)a_{j-1}`$. If $`a_{j-1}\le2a_0`$, then $`q_j\le32n_0^2C_1\varpi=1/(8n_0)`$, so $`a_j\le a_{j-1}(1+4q_j)\le a_{j-1}(1+\frac1{2n_0})`$. By induction $`a_j\le e^{1/2}a_0\le2a_0`$ for all $`j\le n_0`$. Hence
```math
|Z_i|,\ |\chi_i|,\ |G^{(j)}_i|\ \le\ 2a_0\varpi^{-i}\le4C_1(256C_1n_0^3)^{i-1}.\qquad(9.4)
```
$`\chi_1,\chi_2,Z_1,Z_2`$ do not depend on $`n_0`$, so they are bounded by constants; $`Z_1`$ was computed in Lemma 1.1.

*The maps.* By (9.1) and (9.4), on $`B_8`$ we have $`\|\eta^jX_{\chi_j}\|_1\le(j+1)C\eta(C\eta n_0^3)^{j-1}`$ and $`\|\eta^jDX_{\chi_j}\|\le(j+1)^2C\eta(C\eta n_0^3)^{j-1}`$. If $`c_1`$ is small, the sums over $`j`$ are at most $`C\eta\le1`$. Let $`8=\varrho_0\ge\varrho_1\ge\dots\ge\varrho_{n_0}\ge7`$ with $`\varrho_{j-1}-\varrho_j=\sup_{B_8}\|\eta^jX_{\chi_j}\|_1`$. The flow $`\Phi^{(j),\tau}`$, $`0\le\tau\le1`$, of $`\eta^jX_{\chi_j}`$ maps $`B_{\varrho_j}`$ into $`B_{\varrho_{j-1}}`$. Let $`\Phi^{(j)}`$ be the time one map and $`\Phi_\varepsilon=\Phi^{(1)}\circ\dots\circ\Phi^{(n_0)}`$ on $`B_7`$. This gives the claims on $`\Phi_\varepsilon`$ and its inverse. Let $`G^{[j]}=\varepsilon^{-2}H(\varepsilon\,\cdot)\circ\Phi^{(1)}\circ\dots\circ\Phi^{(j)}-\Lambda`$ on $`B_{\varrho_j}`$. As $`\Lambda\circ\Phi^{(j)}-\Lambda=\int_0^1\eta^j(Z_j-G_j^{(j-1)})\circ\Phi^{(j),\tau}d\tau`$ and $`X_{G\circ\Phi}=(D\Phi)^{-1}X_G\circ\Phi`$, we obtain with $`x_j=\sup_{B_{\varrho_j}}\|X_{G^{[j]}}\|_1`$
```math
x_j\le\big(1+2\sup\|\eta^jDX_{\chi_j}\|\big)\big(x_{j-1}+\sup\|\eta^jX_{Z_j-G_j^{(j-1)}}\|_1\big),\qquad x_0\le C\eta .
```
The sums over $`j`$ of the two suprema are $`\le C\eta`$; so $`x_{n_0}\le C\eta`$. All these functions are given by convergent power series, and $`\eta^i`$ marks the part of degree $`2i+2`$. So the terms of order $`\le n_0`$ of $`G^{[n_0]}`$ are $`\sum\eta^iZ_i`$.

*The remainder.* The unscaled objects do not depend on $`\varepsilon`$: $`\Phi_\varepsilon(w)=\varepsilon^{-1}\Phi_{un}(\varepsilon w)`$, where $`\Phi_{un}`$ is composed of the time one maps of the $`X_{\chi_j}`$, and $`R(w)=\varepsilon^{-2}R_{un}(\varepsilon w)`$, $`X_R(w)=\varepsilon^{-1}X_{R_{un}}(\varepsilon w)`$ with $`R_{un}=H\circ\Phi_{un}-\Lambda-\sum_{i\le n_0}Z_i`$. Let $`\varepsilon_*`$ be defined by $`\eta_*:=\varepsilon_*^2=c_1n_0^{-3}`$, and apply the estimates above with $`\varepsilon_*`$. By (9.1) and (9.4) also $`\sum_i\eta_*^i\|X_{Z_i}\|_1\le C\eta_*`$ on $`B_7`$. Hence $`\|X_{R_{un}}\|_1\le C\varepsilon_*\eta_*`$ on $`B_{7\varepsilon_*}`$. The Taylor series of $`X_{R_{un}}`$ at $`0`$ starts with terms of degree $`2n_0+3`$. By the Schwarz lemma, for $`w\in B_5`$ and $`\varepsilon\le\varepsilon_*`$
```math
\|X_R(w)\|_1\le\varepsilon^{-1}C\varepsilon_*\eta_*(\varepsilon/\varepsilon_*)^{2n_0+3}=C\eta_*(\eta/\eta_*)^{n_0+1}\le C(\eta n_0^3/c_1)^{n_0+1},
```
and $`|R(w)|\le2\int_0^1\|X_R(\tau w)\|_1\|w\|_1d\tau`$. $`\square`$

### 9.2 Scaled equations

Let $`\|u(0)\|_1\le\varepsilon\le\varepsilon_0`$, $`1\le N\le\varepsilon^{-1/30}`$. Then $`\|u(t)\|_1\le2\varepsilon`$ for all $`t`$ (Section 1.3). We apply Lemma 9.1 with $`n_0=N+2\le3N`$; here $`\eta n_0^3\le27\varepsilon^{2-1/10}\le c_1`$. Put $`u=\varepsilon\Phi_\varepsilon(v)`$, $`J_n=|v_n|^2`$. Then $`\|v(t)\|_1\le3`$ for all $`t`$, and $`v`$ satisfies the equations with the Hamiltonian
```math
\Lambda+\eta h+R,\qquad h=h_0+\sum_{j=1}^{N+1}\eta^jh_j,\qquad h_0=\lambdaℳ^2-\frac\lambda2|J|^2,\qquad h_j=Z_{j+1}\in𝒫_{j+2},
```
```math
|h_1|\le C,\quad|h_j|\le(CN^3)^j,\qquad|R|+\|X_R\|_1\leℰ:=(C_2\eta N^3)^{N+3}\quad\text{on }B_5.\qquad(9.5)
```
As in (1.6),
```math
\sum\langle n\rangle^2\big|\varepsilon^{-2}|u_n|^2-|v_n|^2\big|\le C\eta.\qquad(9.6)
```
(1.7) holds with $`\eta^{N+3}R_\varepsilon`$ replaced by $`R`$. The vector field $`X_\Lambda`$ is not bounded on $`H^1`$, but $`|\{\Lambda,R\}(v)|=\big|\sum_nn^2(\bar v_n\partial_{\bar v_n}R-v_n\partial_{v_n}R)\big|\le2\|v\|_1\|X_R(v)\|_1`$. As $`\{\Lambda,h\}=0`$, we get $`|\Lambda(v(t))-\Lambda(v(0))|\le C|t|ℰ`$, then $`|h(v(t))-h(v(0))|\le C(1+|t|)ℰ/\eta`$ from the conservation of the energy. On $`\|v\|_1\le3`$ we have $`\sum_{j\ge1}\eta^j|h_j(v)|\le C\eta+C(C\eta N^3)^2\le C\eta`$, because $`\eta N^6\le1`$. As $`ℳ`$ is conserved,
```math
\big||J(t)|^2-|J(0)|^2\big|\le C\eta+C(1+|t|)ℰ/\eta.\qquad(9.7)
```

### 9.3 The point $`J^*`$ and the rational functions

Let $`K=6N`$, so $`A=\sqrt5K`$. Lemma 2.1 and its proof hold with the set $`[-L,L]`$ replaced by $`𝒥`$ and $`2L+1`$ by $`s`$. We apply it to $`J(0)=J(v(0))`$ and $`2r_0`$. This is allowed: by (9.6) and (7.4) $`\big(\sum_{n\notin𝒥}J_n(0)^2\big)^{1/2}\le r_0+C\eta\le2r_0`$. We obtain $`J^*`$, supported in $`𝒥`$, and $`r`$ with
```math
2r_0\le r\le2A^sr_0\le1,\quad|J(0)-J^*|\le r,\quad|J^*|\le|J(0)|\le9,\quad k\cdot J^*=0\ \text{ or }\ |k\cdot J^*|>2Kr\ \text{ for all }k\inℛ_K.\qquad(9.8)
```
Let $`𝒰=\{\|v\|_1<4,\ |J(v)-J^*|<\frac32r\}`$ and $`ℛ^*=\{k\inℛ_K:k\cdot J^*\ne0\}`$. On $`𝒰`$ we have $`|k\cdot J(v)|\ge\frac12Kr`$ for $`k\inℛ^*`$, so
```math
g_k(v):=\frac{Kr/2}{k\cdot J(v)}\in[-1,1]\qquad(k\inℛ^*).
```

A *fraction of type* $`(d,q)`$ is a function on $`𝒰`$ of the form
```math
G=\sum_{(n,m)}c(n,m)\,v_{n_1}\cdots v_{n_d}\bar v_{m_1}\cdots\bar v_{m_d}\prod_{i=1}^{q(n,m)}g_{k^{(i)}(n,m)},\qquad k^{(i)}(n,m)\inℛ^*,\quad q(n,m)\le q,
```
where the sum is over $`(n,m)\inℤ^d\timesℤ^d`$ with $`\sum n_i=\sum m_i`$, $`\sum n_i^2=\sum m_i^2`$, and $`[G]:=\sup|c|<\infty`$. Let $`E\ge1`$ be an absolute constant such that for all $`d\ge1`$ and $`\|v\|_1\le4`$
```math
\sum_{\sum n_i=\sum m_i}|v_{n_1}\cdots\bar v_{m_d}|\le E^d,\qquad\Big\|\Big(\sum_{\sum n_i=\sum m_i,\ m_1=l}|v_{n_1}\cdots v_{n_d}\bar v_{m_2}\cdots\bar v_{m_d}|\Big)_{l}\Big\|_1\le E^d ;
```
it exists because $`H^1(𝕋)`$ is an algebra. For a finite sum $`G=\sum_\alpha G_\alpha`$ of fractions of types $`(d_\alpha,q_\alpha)`$ with $`d_\alpha\le d`$, $`q_\alpha\le q`$ we write $`G\in𝒢(d,q)`$ and let $`\|G\|_{d,q}`$ be the infimum of $`\sum_\alpha[G_\alpha]E^{d_\alpha}`$ over all such representations. It does not increase when $`d`$ or $`q`$ increases. On $`𝒰`$ we have for $`G\in𝒢(d,q)`$ and $`G'\in𝒢(d',q')`$:
```math
|G|\le\|G\|_{d,q},\qquad\|X_G\|_1\le\Big(d+\frac{8q}r\Big)\|G\|_{d,q},\qquad(9.9)
```
```math
\{G,G'\}\in𝒢(d+d',q+q'+1),\qquad\|\{G,G'\}\|_{d+d',q+q'+1}\le\Big(2dd'+\frac{4(qd'+q'd)}r\Big)\|G\|_{d,q}\,\|G'\|_{d',q'}.\qquad(9.10)
```

*Proof of (9.9), (9.10).* It suffices to consider single fractions. The first estimate is clear. We have $`\partial_{\bar v_l}g_k=-g_k^2\,\frac2{Kr}\,k_lv_l`$, and $`\big(\sum\langle l\rangle^2|k_lv_l|^2\big)^{1/2}\le K\|v\|_1\le4K`$; so the derivative of one denominator contributes at most $`\frac8r[G]E^d`$ to $`\|X_G\|_1`$, and the derivatives of the monomials contribute at most $`d[G]E^d`$. For the bracket we distinguish three cases. (i) Both derivatives fall on monomials. There are $`2dd'`$ ways to contract one factor of the first with one factor of the second monomial. The contracted index is determined by the other indices (momentum), the resonance relation is preserved, and so each way gives a fraction of type $`(d+d'-1,q+q')`$ with coefficients at most $`[G][G']`$. (ii) One derivative falls on a denominator $`g_k`$ of $`G`$ and the other one on the monomial $`𝔪'`$ of $`G'`$ with the indices $`(n',m')`$. Then
```math
\{g_k,𝔪'\}=\frac{2i\,\nu}{Kr}\,g_k^2\,𝔪',\qquad\nu=\sum_lk_l\big(\#\{i:m_i'=l\}-\#\{i:n_i'=l\}\big),\qquad|\nu|\le2d'K .
```
So we get a fraction of type $`(d+d',q+q'+1)`$ with coefficients at most $`\frac{4d'}r[G][G']`$; there are at most $`q`$ denominators. The other case is symmetric. (iii) Functions of $`J`$ commute. $`\square`$

The regularity of these functions is discussed in Correction S-4 in CORRECTIONS.md. A fraction is the sum of its harmonic components $`G_\kappa`$ (restrict the sum to the $`(n,m)`$ with $`\sum_i(e_{m_i}-e_{n_i})=\kappa`$), and by (2.4)
```math
\{G_\kappa,h_0\}=-i\lambda(\kappa\cdot J)G_\kappa,\qquad\{G_\kappa,Q\}=i(\kappa\cdot J^*)G_\kappa,\qquad Q:=J^*\cdot J(v).\qquad(9.11)
```
The component $`G_\kappa`$ depends only on the function $`G`$: it is a Fourier coefficient of $`\theta\mapsto G((e^{i\theta_n}v_n)_n)`$, and $`𝒰`$ is invariant under these rotations. In every representation of $`G\in𝒢(d,q)`$ it is obtained by restricting the sums. So for numbers $`b_\kappa`$ with $`|b_\kappa|\le b`$ the sum $`\sum_\kappa b_\kappa G_\kappa`$ is well defined, and $`\|\sum_\kappa b_\kappa G_\kappa\|_{d,q}\le b\,\|G\|_{d,q}`$.

### 9.4 An approximate integral

**Lemma 9.2.** *There is a constant $`c_2>0`$ such that with $`\varpi:=c_2r^2N^{-5}`$ the following holds if $`\eta\le\varpi`$. There is a function $`\widetilde Q`$ on $`𝒰`$, invariant under the flow of $`\Lambda`$, with*
```math
|\widetilde Q-Q|\le\frac\eta\varpi\,r,\qquad|\{\widetilde Q,h\}|\le C r^2\Big(\frac\eta\varpi\Big)^{N+1},\qquad\|X_{\widetilde Q}\|_1\le C .
```

*Proof.* We consider formal power series $`G=\sum_{j=1}^N\eta^jG_j`$ modulo $`\eta^{N+1}`$ and use
```math
\langle G\rangle_0=\sum_j\varpi^j\|G_j\|_{3j,2j-2}\ \text{ if }G_j\in𝒢(3j,2j-2),\qquad\langle G\rangle_1=\sum_j\varpi^j\|G_j\|_{3j,2j-1}\ \text{ if }G_j\in𝒢(3j,2j-1).
```
By (9.10) a bracket with an element of $`𝒢(3j,2j-1)`$ maps $`𝒢(3i,2i-2)`$ into $`𝒢(3(i+j),2(i+j)-2)`$ and $`𝒢(3i,2i-1)`$ into $`𝒢(3(i+j),2(i+j)-1)`$. In all brackets below to which (9.10) is applied, one factor is in $`𝒢(3j,2j-1)`$, $`j\le N`$, and the other one is in $`𝒢(3i,2i-1)`$, $`i\le N`$, or it is some $`h_{i}\in𝒢(i+2,0)`$, $`i\le N+1`$. For them the factor in (9.10) is at most
```math
\Gamma:=66N^2/r .\qquad(9.12)
```
By (9.5) $`\|h_j\|_{j+2,0}\le|h_j|E^{j+2}\le(C_3N^3)^j`$ for $`1\le j\le N+1`$. We take $`c_2\le\min(1,|\lambda|)/(704C_3)`$; then
```math
a_0:=\sum_{j=1}^{N+1}\varpi^j\|h_j\|_{j+2,0}\le2C_3N^3\varpi=2C_3c_2r^2N^{-2}.
```

*Step 1: normal form.* We construct $`\chi_j\in𝒢(3j,2j-1)`$, $`j=1,\dots,N`$, such that
```math
e^{\eta^N\mathrm{ad}_{\chi_N}}\cdots e^{\eta\,\mathrm{ad}_{\chi_1}}h=h_0+\sum_{j=1}^N\eta^jY_j\ \ (\mathrm{mod}\ \eta^{N+1}),\qquad\{Y_j,Q\}=0.\qquad(9.13)
```
Let $`h_0+G^{(j-1)}`$ be the result of the first $`j-1`$ steps, $`G^{(0)}=\sum_{i\le N}\eta^ih_i`$, where the terms of order $`<j`$ commute with $`Q`$ and the term of order $`i`$ is in $`𝒢(3i,2i-2)`$. The harmonics $`\kappa\inℛ`$ of $`G_j:=G^{(j-1)}_j`$ satisfy $`|\kappa|_1\le6j\le K`$. Let $`Y_j`$ be the sum of the components with $`\kappa\cdot J^*=0`$; by (9.11) $`\{Y_j,Q\}=0`$. For the other components $`\kappa\inℛ^*`$ and we put
```math
\chi_j=\sum_{\kappa\inℛ^*}\frac i{\lambda\,\kappa\cdot J}G_{j,\kappa}=\frac{2i}{\lambda Kr}\sum_{\kappa\inℛ^*}g_\kappa G_{j,\kappa},\qquad\|\chi_j\|_{3j,2j-1}\le\frac{\|G_j\|_{3j,2j-2}}{3|\lambda|Nr},\qquad\{h_0,\chi_j\}=Y_j-G_j .
```
Let $`q_j=\Gamma\varpi^j\|\chi_j\|_{3j,2j-1}`$ and $`a_j=\langle G^{(j)}\rangle_0`$ for $`j\ge1`$; note $`\langle G^{(0)}\rangle_0\le a_0`$. As in the proof of Lemma 9.1 we get $`a_j\le a_{j-1}(1+2(e^{q_j}-1))`$; the new terms of order $`i>j`$ are in $`𝒢(3i,2i-2)`$, because $`\{h_0,\chi_j\}=Y_j-G_j\in𝒢(3j,2j-2)`$ and by (9.10). If $`a_{j-1}\le2a_0`$, then
```math
q_j\le\frac{66N^2}r\cdot\frac{2a_0}{3|\lambda|Nr}=\frac{44N}{|\lambda|r^2}a_0\le\frac{88C_3c_2}{|\lambda|N}\le\frac1{8N},
```
so $`a_j\le a_{j-1}(1+\frac1{2N})`$. By induction $`a_j\le2a_0`$ for all $`j\le N`$, and $`\sum_{j\le N}q_j\le\frac18`$.

*Step 2: definition of $`\widetilde Q`$.* Let $`T`$ be the product of exponentials in (9.13), an automorphism of the Poisson algebra of formal power series in $`\eta`$ whose coefficients are functions on $`𝒰`$. Since $`\{Q,Th\}=0`$ modulo $`\eta^{N+1}`$, we have $`\{T^{-1}Q,h\}=0`$ modulo $`\eta^{N+1}`$. Let $`\widetilde Q=Q+\sum_{j=1}^N\eta^jQ_j`$ be the truncation of $`T^{-1}Q`$. Here $`T^{-1}=e^{-\eta\,\mathrm{ad}_{\chi_1}}\cdots e^{-\eta^N\mathrm{ad}_{\chi_N}}`$; put $`Q^{(N+1)}=Q`$, $`Q^{(j)}=e^{-\eta^j\mathrm{ad}_{\chi_j}}Q^{(j+1)}`$. By (9.11) $`\{Q,\chi_j\}`$ is obtained from $`\chi_j`$ by multiplying the components with $`-i\kappa\cdot J^*`$, and $`|\kappa\cdot J^*|\le K|J^*|\le54N`$. Hence, modulo $`\eta^{N+1}`$,
```math
\langle Q^{(j)}-Q\rangle_1\le e^{q_j}\langle Q^{(j+1)}-Q\rangle_1+e^{q_j}\,54N\varpi^j\|\chi_j\|_{3j,2j-1} ,
```
```math
\langle\widetilde Q-Q\rangle_1\le e^{1/8}\,54N\sum_j\varpi^j\|\chi_j\|_{3j,2j-1}=e^{1/8}\,54N\,\Gamma^{-1}\sum_jq_j\le\frac r{8N}.\qquad(9.14)
```
Since $`\eta\le\varpi`$, this implies $`|\widetilde Q-Q|\le\sum_j\eta^j\|Q_j\|_{3j,2j-1}\le\frac\eta\varpi\cdot\frac r{8N}`$ on $`𝒰`$. By (9.9), and as $`\|X_Q\|_1=\|(J^*_nv_n)\|_1\le36`$,
```math
\|X_{\widetilde Q}\|_1\le36+\sum_{j\le N}\eta^j\Big(3j+\frac{16j}r\Big)\|Q_j\|_{3j,2j-1}\le36+\frac{19N}r\cdot\frac r{8N}\le39 .
```

*Step 3: the error.* In $`\{\widetilde Q,h\}`$ the terms of order $`\le N`$ in $`\eta`$ vanish. The others are $`\eta^i\{Q_j,h_{i-j}\}`$ with $`N+1\le i\le2N+1`$, $`0\le j\le N`$, $`1\le i-j\le N+1`$, where $`Q_0=Q`$. Since $`\eta^i\le(\eta/\varpi)^{N+1}\varpi^i`$ for $`i\geq N+1`$, the sum of the terms with $`j\ge1`$ is bounded by
```math
\Big(\frac\eta\varpi\Big)^{N+1}\Gamma\,\langle\widetilde Q-Q\rangle_1\,a_0\le\Big(\frac\eta\varpi\Big)^{N+1}\frac{66N^2}r\cdot\frac r{8N}\cdot\frac{2C_3c_2r^2}{N^2}\le C r^2\Big(\frac\eta\varpi\Big)^{N+1}.
```
For $`j=0`$ only $`\eta^{N+1}\{Q,h_{N+1}\}`$ occurs. The harmonics of $`h_{N+1}`$ satisfy $`|\kappa\cdot J^*|\le2(N+3)\cdot9\le72N`$, so this term is at most $`72N\eta^{N+1}\|h_{N+1}\|_{N+3,0}\le72N(\eta/\varpi)^{N+1}a_0\le Cr^2(\eta/\varpi)^{N+1}`$. $`\square`$

### 9.5 Confinement and end of the proof

Let $`|t|\le\varepsilon^{-N-2}`$ and suppose that $`v(\tau)\in𝒰`$ for all $`\tau`$ between $`0`$ and $`t`$. We have $`r\ge2\varepsilon^{1/3}`$ and $`N\le\varepsilon^{-1/30}`$, so
```math
\frac\eta\varpi=\frac{\varepsilon^2N^5}{c_2r^2}\le\frac{\varepsilon^{2-1/6-2/3}}{4c_2}=C_5\,\varepsilon^{7/6}\le\varepsilon,\qquad C_5=\frac1{4c_2},\quad C_5\varepsilon^{1/6}\le1\qquad(\varepsilon\le\varepsilon_0).\qquad(9.15)
```
We may take $`c_2\le1/C_2`$ with the constant $`C_2`$ of (9.5): this constant was fixed before Lemma 9.2, and Lemma 9.2 remains true if $`c_2`$ is replaced by a smaller number. Then $`C_2\eta N^3\le\eta/\varpi`$, so $`ℰ\le(C_2\eta N^3)^2(\eta/\varpi)^{N+1}`$. Since $`|t|\le\varepsilon^{-N-2}`$, (9.15) gives
```math
|t|\,\eta\Big(\frac\eta\varpi\Big)^{N+1}\le\varepsilon^{-N}\varepsilon^{N+1}\big(C_5\varepsilon^{1/6}\big)^{N+1}\le\varepsilon,\qquad\frac{|t|\,ℰ}\eta\le(C_2N^3)^2\,|t|\,\eta\Big(\frac\eta\varpi\Big)^{N+1}\le C\varepsilon^{1-1/5}.\qquad(9.16)
```
By (1.7) and Lemma 9.2,
```math
|Q(t)-Q(0)|\le2\frac\eta\varpi r+|t|\sup_{𝒰}\big|\{\widetilde Q,\eta h+R\}\big|\le2\varepsilon r+C|t|\Big(\eta r^2\Big(\frac\eta\varpi\Big)^{N+1}+ℰ\Big)\le2\varepsilon r+C\varepsilon r^2+C\varepsilon^{2+4/5} .
```
With (9.7) and (9.16)
```math
|J(t)-J^*|^2=|J(t)|^2-2Q(t)+|J^*|^2\le|J(0)-J^*|^2+C\big(\varepsilon^{4/5}+\varepsilon r+\varepsilon r^2\big)\le r^2+C\big(\varepsilon^{4/5}+\varepsilon r+\varepsilon r^2\big)\le\tfrac54r^2
```
for $`\varepsilon\le\varepsilon_0`$, because $`r\ge2\varepsilon^{1/3}`$. Since $`\frac54<\frac94`$ and $`\|v(t)\|_1\le3`$, a continuity argument shows that $`v(t)\in𝒰`$ for all $`|t|\le\varepsilon^{-N-2}`$. Hence $`|J(t)-J(0)|\le(\sqrt{5/4}+1)r\le\frac52r\le5A^sr_0`$. With (9.6) at the times $`0`$ and $`t`$ we obtain the first estimate in (7.5), since $`2C\eta\le r_0`$.

*The weighted sum.* $`\sum_{n\in𝒥}\langle n\rangle^2|J_n(t)-J_n(0)|\le w_{𝒥}\cdot5A^sr_0`$. By Section 9.2 and (9.16) $`|\Lambda(v(t))-\Lambda(v(0))|\le C|t|ℰ\le C\eta`$, and $`ℳ(v)`$ is conserved; so
```math
\sum_{n\notin𝒥}\langle n\rangle^2J_n(t)\le\sum_{n\notin𝒥}\langle n\rangle^2J_n(0)+C\eta+5w_{𝒥}A^sr_0 .
```
Therefore $`\sum_n\langle n\rangle^2|J_n(t)-J_n(0)|\le2\sum_{n\notin𝒥}\langle n\rangle^2J_n(0)+C\eta+10w_{𝒥}A^sr_0`$. With (9.6) at the times $`0`$ and $`t`$ this gives the second estimate in (7.5). Theorem 5 is proved. $`\square`$

### 9.6 Proof of the corollaries

*Corollary 5.1.* Constants $`C`$ may now depend also on $`\delta,g_0,K_0`$, but not on $`g`$. By hypothesis $`L=L_g(\varepsilon)\ge L_0`$, and $`L_0\ge5`$, $`L_0\ge1/\delta`$. The function $`l\mapsto l\,g(l)`$ is increasing, so $`L`$ is well defined and $`2(L+1)g(L+1)\ge\frac13\log\frac1\varepsilon`$. For $`n\ge L+1`$ we have $`ng(n)\ge(L+1)g(L+1)+(n-L-1)g_0`$. Hence
```math
\varepsilon^{-2}\Big(\sum_{|n|>L}I_n(0)^2\Big)^{1/2}\le CK_0^2e^{-2(L+1)g(L+1)}\le C_6\varepsilon^{1/3},\qquad\varepsilon^{-2}\sum_{|n|>L}\langle n\rangle^2I_n(0)\le CL^2\varepsilon^{1/3}.
```
We apply Theorem 5 with $`𝒥=[-L,L]\capℤ`$, $`s=2L+1`$, $`r_0=C_6\varepsilon^{1/3}`$ ($`C_6\ge1`$) and $`N=\lfloor\frac1{14}e^{(1-\delta)g(L)}\rfloor\ge1`$. As $`6\sqrt5<14`$, $`A=6\sqrt5N\le e^{(1-\delta)g(L)}`$, and by the definition of $`L`$ and $`L\ge1/\delta`$
```math
A^{2L+1}\le\exp\Big((1-\delta)\big(1+\tfrac1{2L}\big)\,2Lg(L)\Big)\le\exp\Big(\big(1-\tfrac\delta2\big)\tfrac13\log\tfrac1\varepsilon\Big)=\varepsilon^{-\frac13+\frac\delta6}.
```
So $`A^sr_0\le C_6\varepsilon^{\delta/6}\le\frac12`$ for $`\varepsilon\le\varepsilon_0`$. Moreover $`N\le e^{g(L)}\le\varepsilon^{-1/(6L)}\le\varepsilon^{-1/30}`$. Thus (7.5) holds for $`|t|\le\varepsilon^{-N-2}`$. Since $`L\le\log(1/\varepsilon)/(6g_0)`$ and $`w_{𝒥}\le CL^{5/2}`$, its right side is at most $`C\varepsilon^2\big((\log\frac1\varepsilon)^{5/2}\varepsilon^{\delta/6}+(\log\frac1\varepsilon)^2\varepsilon^{1/3}+\varepsilon^2\big)\le\varepsilon^{2+\delta/8}`$ for small $`\varepsilon`$. $`\square`$

*The examples.* If $`g\equiv a\ge g_0`$, then $`L_g(\varepsilon)\ge L_0`$ holds as soon as $`2L_0a<\frac13\log\frac1\varepsilon`$. If $`g(n)=b\log(e+n)`$, $`g_0=b`$, then $`L_g(\varepsilon)\ge(\log\frac1\varepsilon)^{1-\delta}`$ for small $`\varepsilon`$, and $`e^{(1-\delta)g(L)}\ge(\log\frac1\varepsilon)^{(1-\delta)^2b}`$. If $`g(n)=\max(1,n^\beta)`$, $`g_0=1`$, then $`L_g(\varepsilon)\ge c(\log\frac1\varepsilon)^{1/(1+\beta)}`$. Since $`\varepsilon^{-N}=\exp(N\log\frac1\varepsilon)`$ and $`\delta`$ is arbitrary, the stated times follow; constant factors are absorbed by a small change of $`\delta`$ or $`c`$.

*Remark (data without the factor $`\varepsilon`$).* Corollary 5.1 remains true if the condition on the data is replaced by $`|u_n(0)|\le K_0e^{-|n|g(|n|)}`$ and $`\|u(0)\|_1\le\varepsilon`$, with
```math
L=\max\{l:\ 2l\,g(l)<\tfrac73\log\tfrac1\varepsilon\}\ge L_0,\qquad N=\Big\lfloor\tfrac1{14}e^{(1-\delta)g(L)/7}\Big\rfloor\ge1 .
```
Indeed the two tails are then at most $`C\varepsilon^{-2}e^{-2(L+1)g(L+1)}\le C\varepsilon^{1/3}`$ and $`CL^2\varepsilon^{1/3}`$; further $`A^{2L+1}\le\exp(\frac17(1-\frac\delta2)2Lg(L))\le\varepsilon^{-\frac13+\frac\delta6}`$ and $`N\le e^{g(L)/7}\le\varepsilon^{-1/(6L)}\le\varepsilon^{-1/30}`$. The rest is unchanged. With $`g(n)=\max(1,cn^{\beta})`$ this contains the class of data of Corollary 1.4 in [B], for periodic boundary conditions, with a time of the same form.

*Corollary 5.2.* Take $`r_0=\varepsilon^{1/3}`$ and $`N=\lfloor\varepsilon^{-1/(30s)}\rfloor\le\varepsilon^{-1/30}`$. Then $`A^sr_0\le(6\sqrt5)^s\varepsilon^{-1/30+1/3}=(6\sqrt5)^s\varepsilon^{3/10}\le\frac12`$ for $`\varepsilon\le\varepsilon_0(s)`$, and $`\varepsilon^{-N}\ge\exp\big((\varepsilon^{-1/(30s)}-1)\log\frac1\varepsilon\big)\ge\exp(\varepsilon^{-1/(30s)})`$ for small $`\varepsilon`$. $`\square`$

---

## 10. Proof of Theorem 6

**Idea.** In the proof of Theorem 3 the two free directions were spread over blocks of five modes on one side of the frequency axis, and all actions decreased by the factor $`B^{-1}`$ per block. Now almost all modes on both sides are arranged in one long chain, which loses almost a factor $`B`$ *per mode* ($`B^r`$ per block of $`d=r+9`$ modes). Up to constants and for $`r\to\infty`$ this is the largest loss which Theorem 1 allows for resonances of order $`CB`$, and it is the reason for the exponent $`1`$. A second free direction is necessary, since the actions cannot move along a line without changing the energy. It uses only one mode per block of $`d`$ modes, and it decreases only by $`B^{-1}`$ per block. So it is much larger than the size $`e^{-2a|n|}`$ which is allowed for the data. But at time $`0`$ the orbit has only a very small component in this direction (of size $`\alpha_0`$, a power of $`\varepsilon`$), and this component grows along the orbit up to size $`1`$.

### 10.1 Blocks, cells and stations

In Section 10 the integer $`r\ge1`$ is fixed, $`d=r+9`$, and $`c,C>0`$ denote constants which depend only on $`r`$. $`𝒬`$ is the space of the functions $`n\mapsto q(n)`$ on $`ℤ`$, $`q`$ a polynomial of degree $`\le2`$; an integer vector $`k`$ with finite support is in $`ℛ`$ if and only if $`k\perp𝒬`$. $`e_n`$ is the unit vector at the frequency $`n`$. For $`t\inℤ`$ the block $`[td,(t+1)d)`$ is divided into

* the *cell* $`I_t=\{td,\dots,td+r+2\}`$, the *station* $`S_t=\{td+r+3,\dots,td+r+6\}`$, the *node* $`\nu_t=td+r+7`$, and the *reserve frequency* $`s_t=td+r+8`$.

*Cells.* The orthogonal complement of $`𝒬`$ in $`ℝ^{I_t}`$ has dimension $`r`$ and a rational basis. By the Gram–Schmidt process it has a basis of $`r`$ pairwise orthogonal integer vectors $`\eta_{t,1},\dots,\eta_{t,r}`$. As $`𝒬`$ is translation invariant, we can take the translates of one fixed family. So $`\eta_{t,i}\inℛ`$ and $`|\eta_{t,i}|_1\le C`$. We number the cells in the order $`I_0,I_{-1},I_1,I_{-2},I_2,\dots`$: the cell number $`u\ge1`$ is $`I_{t(u)}`$ with $`t(u)=\frac{u-1}2`$ for odd $`u`$ and $`t(u)=-\frac u2`$ for even $`u`$. For $`j=(u-1)r+i`$ with $`u\ge1`$, $`1\le i\le r`$, let $`\eta_j=\eta_{t(u),i}`$. The vectors $`\eta_1,\eta_2,\dots`$ are pairwise orthogonal.

*Stations.* On a station we use the vectors $`h=(1,1,1,2)`$ and $`\mathsf k=(-1,3,-3,1)`$. $`\mathsf k`$ spans the orthogonal complement of $`𝒬`$ in $`ℝ^{S_t}`$, and $`\mathsf k\cdot h=1`$. Hence:

*For every $`t`$ and every integer vector $`z`$ with finite support there is exactly one $`T_tz\inℤ^{S_t}`$ with $`T_tz\perp h`$ and $`z-T_tz\inℛ`$. $`T_t`$ is linear, and $`|T_tz|_1\le C|z|_1`$ if the support of $`z`$ is contained in the blocks with the numbers $`t-3,\dots,t+3`$.* $`\hfill(10.1)`$

Indeed, let $`n_0`$ be the first element of $`S_t`$ and $`M_j=\sum_nz_n(n-n_0)^j`$. Since $`l^2\equiv l`$ mod $`2`$, $`z_2'=\frac12(M_2-M_1)`$ is an integer. The vector $`z'=(M_0-z_1'-z_2',z_1',z_2',0)`$ with $`z'_1=M_1-2z'_2`$ satisfies $`z-z'\perp𝒬`$. The other vectors in $`ℤ^{S_t}`$ with this property are $`z'+l\,\mathsf k`$, $`l\inℤ`$, and exactly one of them is orthogonal to $`h`$, namely that with $`l=-z'\cdot h`$. We extend $`T_t`$ to rational vectors by linearity.

With the help of $`T_t`$ we define the integer vectors $`y_t`$, $`𝐟_i`$ and $`\zeta_{t,j}`$. All of them are in $`ℛ`$, have $`|\cdot|_1\le C`$, and are *orthogonal to $`h`$ on every station*. (The auxiliary vectors $`a_i,a_i^*`$ are only in $`h^\perp\subsetℝ^{S_0}`$.)

* $`y_t=e_{\nu_t}-T_te_{\nu_t}`$, $`t\ge1`$ (this is $`e_{\nu_t}`$ plus the vector $`(-4,11,-9,1)`$ on $`S_t`$).
* Let $`a_i=T_0e_{\nu_{i-2}}`$, $`i=0,1,2`$. These three vectors are linearly independent, because their products with $`q\in𝒬`$ are $`q(\nu_{-2}),q(\nu_{-1}),q(\nu_0)`$. So they are a basis of the space $`h^\perp\subsetℝ^{S_0}`$. Let $`a_0^*,a_1^*,a_2^*`$ be the dual basis of the same space, $`a_i^*\cdot a_j=\delta_{ij}`$. These vectors are rational; let $`d_0\inℕ`$, depending only on $`r`$, be such that $`d_0a_i^*\inℤ^{S_0}`$. Put
```math
𝐟_i=d_0(a_i^*-T_1a_i^*)\quad(i=0,1,2),\qquad𝐟_i=d_0\,y_{i-2}\quad(i\ge3).
```
* $`\zeta_{t,j}=z_{t,j}-T_{t+1}z_{t,j}`$, $`t\ge1`$, $`j=1,2,3`$, where $`z_{t,1},z_{t,2},z_{t,3}`$ is a basis of the lattice $`ℤ^{S_t}\cap h^\perp`$ (translates of one fixed basis).

### 10.2 Linear algebra

Let $`B\ge4`$ and $`m\ge5`$ be integers and $`\kappa=B^{-m}`$.

*A sequence with vanishing moments.* Let $`w_i=B^{-i}`$ for $`0\le i\le m-1`$ and $`w_i=0`$ for all other $`i\inℤ`$, and
```math
\xi_i=-w_i+3w_{i-1}-3w_{i-2}+w_{i-3} .
```
Since this is a third difference, $`\sum_i\xi_iq(i)=0`$ for $`q\in𝒬`$. We have $`\xi_i=0`$ for $`i<0`$ and for $`i>m+2`$, $`\xi_0=-1`$, $`\xi_1=3-\frac1B`$, $`\xi_2=-3+\frac3B-\frac1{B^2}`$,
```math
\xi_i=(1-\tfrac1B)^3B^{3-i}\ (3\le i\le m-1),\quad\xi_m=\frac{B^2-3B+3}{B^{m-1}},\quad\xi_{m+1}=\frac{B-3}{B^{m-1}},\quad\xi_{m+2}=\frac1{B^{m-1}} .
```
As $`B\ge4`$, this gives
```math
\tfrac14B^{3-i}\le\xi_i\le B^{3-i}\qquad(3\le i\le m+2).\qquad(10.2)
```
The sequence satisfies the $`m+2`$ equations $`\mathsf r_i(\xi)=0`$, $`0\le i\le m+1`$, where
```math
\begin{aligned}&\mathsf r_0(\xi)=B\xi_1+(3B-1)\xi_0,\quad\mathsf r_1(\xi)=B\xi_2-\xi_1-3B\xi_0,\quad\mathsf r_2(\xi)=B\xi_3-\xi_2+B\xi_0,\\&\mathsf r_i(\xi)=B\xi_{i+1}-\xi_i\ (3\le i\le m-2),\quad\mathsf r_{m-1}(\xi)=B\xi_m-\xi_{m-1}-\xi_{m+2},\\&\mathsf r_m(\xi)=B\xi_{m+1}-\xi_m+3\xi_{m+2},\quad\mathsf r_{m+1}(\xi)=(B-3)\xi_{m+2}-\xi_{m+1}.\end{aligned}\qquad(10.3)
```
Indeed $`Bw_{i+1}-w_i`$ is $`B`$ for $`i=-1`$, $`-B^{-(m-1)}`$ for $`i=m-1`$ and $`0`$ otherwise. If we take third differences and use $`\xi_0=-1`$, $`\xi_{m+2}=B^{-(m-1)}`$, we get (10.3). *Every solution of the equations (10.3) is a multiple of $`\xi`$:* the equations number $`m+1,m,\dots,3`$ determine $`\xi_{m+1},\dots,\xi_3`$ from $`\xi_{m+2}`$, and the first three give $`\xi_2=B\xi_3+B\xi_0`$, $`\xi_1=B\xi_2-3B\xi_0`$ and then $`-(B-1)^3\xi_0=B^3\xi_3`$.

*Locks, couplings, free directions.* Let $`\mathsf r_i(𝐟)`$, $`0\le i\le m+1`$, be the vector which we get from (10.3) if we replace the numbers $`\xi_j`$ by the vectors $`𝐟_j`$. Let
```math
𝒦=𝒦_{B,m}=\{B\eta_{j+1}-\eta_j:1\le j\le2mr-1\}\cup\{\mathsf r_i(𝐟):0\le i\le m+1\}\cup\{\zeta_{t,j}:1\le t\le m-1,\ j=1,2,3\},
```
```math
Y_1=\eta_{2mr},\qquad Y_2=y_m,\qquad E_1=\sum_{j=1}^{2mr}\frac{B^{-(j-1)}}{|\eta_j|^2}\,\eta_j,\qquad E_2=\sum_{i=0}^2\xi_ia_i+\sum_{t=1}^m\xi_{t+2}\,e_{\nu_t}.
```
All these vectors are supported in $`𝒞=\bigcup_{-m\le t\le m-1}I_t\cup\bigcup_{0\le t\le m}S_t\cup\{\nu_1,\dots,\nu_m\}`$. On $`𝒞`$ let
```math
J^0=B^{-(u-1)r}\ \text{on the cell number }u\ (1\le u\le2m),\qquad J^0=B^{-2rt}h\ \text{on }S_t\ (0\le t\le m),\qquad J^0_{\nu_t}=0 .\qquad(10.4)
```

**Lemma 10.1.** *Let $`V=\mathrm{span}\,𝒦`$ and $`U=\mathrm{span}(E_1,E_2)`$.*

*(a) The elements of $`𝒦`$ are linearly independent, $`V\perp U`$, $`E_1\perp E_2`$, $`V\oplus U=V+ℝY_1+ℝY_2`$, and $`J^0\perp V\oplus U`$.*

*(b) $`Y_1\cdot E_1=B^{-(2mr-1)}`$, $`Y_2\cdot E_2=B^{-(m-1)}`$, $`Y_1\cdot E_2=Y_2\cdot E_1=0`$, and $`c\le|E_1|,|E_2|\le C`$.*

*(c) On the cell number $`u`$ we have $`|E_{1,n}|\le2B^{-(u-1)r}`$ and $`E_{2,n}=0`$; on $`S_0`$ $`|E_{2,n}|\le C`$; $`\frac14B^{-(t-1)}\le E_{2,\nu_t}=\xi_{t+2}\le B^{-(t-1)}`$; all other components of $`E_1,E_2`$ vanish.*

*(d) $`|k|_1\le CB`$ for $`k\in𝒦`$, every $`n`$ belongs to the support of at most $`C`$ elements of $`𝒦`$, and $`\sum_{k\in𝒦}(k\cdot Q)^2\ge\kappa^{C}|Q|^2`$ for $`Q\in V`$.*

*Proof.* (a) Let $`V_1`$ be the span of the vectors $`B\eta_{j+1}-\eta_j`$ and $`V_2`$ the span of the $`\mathsf r_i(𝐟)`$ and $`\zeta_{t,j}`$. $`V_1,E_1,Y_1`$ live on the cells, and $`V_2,E_2,Y_2`$ on the other frequencies of $`𝒞`$.

*First chain.* The vectors $`B\eta_{j+1}-\eta_j`$ ($`1\le j<2mr`$) and $`\eta_{2mr}=Y_1`$ form a basis of $`\mathrm{span}(\eta_1,\dots,\eta_{2mr})\ni E_1`$. As $`\eta_j\cdot E_1=B^{-(j-1)}`$, we have $`(B\eta_{j+1}-\eta_j)\cdot E_1=0`$. So $`V_1\oplusℝE_1=V_1+ℝY_1`$. $`J^0`$ is constant on every cell, hence orthogonal to all $`\eta_j`$.

*Second chain.* Let $`ℍ_2`$ be the space of all vectors $`x`$ on $`S_0\cup\dots\cup S_m\cup\{\nu_1,\dots,\nu_m\}`$ with $`x\perp𝒬`$ and $`x|_{S_t}\perp h`$ for $`0\le t\le m`$. $`\dimℍ_2\ge4(m+1)+m-3-(m+1)=4m`$. All $`\mathsf r_i(𝐟),\zeta_{t,j}`$ and $`Y_2`$ are in $`ℍ_2`$. Also $`E_2\inℍ_2`$: for $`q\in𝒬`$ we have $`a_i\cdot q=q(\nu_{i-2})`$, so $`E_2\cdot q=\sum_i\xi_iq(\nu_{i-2})=0`$, because $`i\mapsto q(\nu_{i-2})`$ is a quadratic polynomial. Next, $`𝐟_i\cdot E_2=d_0\xi_i`$ for $`0\le i\le m+2`$: $`E_2`$ vanishes on $`S_t`$, $`t\ge1`$, so for $`i\le2`$ the product is $`d_0a_i^*\cdot\sum_j\xi_ja_j=d_0\xi_i`$, and for $`i\ge3`$ it is $`d_0E_{2,\nu_{i-2}}=d_0\xi_i`$. Hence $`\mathsf r_i(𝐟)\cdot E_2=d_0\mathsf r_i(\xi)=0`$. Clearly $`\zeta_{t,j}\cdot E_2=0`$. So $`E_2\perp V_2`$.

*Claim: if $`x\inℍ_2`$ and $`x\perp V_2`$, then $`x\inℝE_2`$.* Let $`\mathsf P`$ be the orthogonal projection of $`ℝ^{S_t}`$ onto $`h^\perp`$. As $`\mathsf k\cdot h\ne0`$, $`h`$ is not the restriction of an element of $`𝒬`$; so $`q\mapsto\mathsf P(q|_{S_t})`$ is injective on $`𝒬`$, and by dimension it is bijective from $`𝒬`$ to $`h^\perp\subsetℝ^{S_t}`$. Let $`q_t\in𝒬`$ be such that $`x|_{S_t}=\mathsf P(q_t|_{S_t})`$, $`1\le t\le m`$. For $`1\le t\le m-1`$
```math
0=\zeta_{t,j}\cdot x=z_{t,j}\cdot q_t-T_{t+1}z_{t,j}\cdot q_{t+1}=z_{t,j}\cdot(q_t-q_{t+1}),
```
since $`z_{t,j}-T_{t+1}z_{t,j}\perp𝒬`$. As the $`z_{t,j}`$ span $`h^\perp`$, $`\mathsf P((q_t-q_{t+1})|_{S_t})=0`$, so $`q_t=q_{t+1}`$. Hence there is one $`q\in𝒬`$ with $`x|_{S_t}=\mathsf P(q|_{S_t})`$ for $`1\le t\le m`$. Let $`x'=x-q`$ on $`S_0\cup\{\nu_1,\dots,\nu_m\}`$. For $`i\geq 3`$ we get $`𝐟_i\cdot x=d_0(x_{\nu_{i-2}}-T_{i-2}e_{\nu_{i-2}}\cdot q)=d_0x'_{\nu_{i-2}}`$, and for $`i\le2`$ we get $`𝐟_i\cdot x=d_0(a_i^*\cdot x-T_1a_i^*\cdot q)=d_0a_i^*\cdot x'|_{S_0}`$. The equations $`0=\mathsf r_i(𝐟)\cdot x=\mathsf r_i\big((𝐟_j\cdot x)_j\big)`$ and the uniqueness in (10.3) show that there is $`\tau\inℝ`$ with $`𝐟_i\cdot x=d_0\tau\xi_i`$ for all $`i`$. So $`x_{\nu_t}=q(\nu_t)+\tau\xi_{t+2}`$, and $`\mathsf P(x'|_{S_0})=\tau\sum_{i\le2}\xi_ia_i`$, i.e. $`x|_{S_0}=\mathsf P(q|_{S_0})+\tau E_2|_{S_0}`$. Therefore $`x-\tau E_2`$ is equal to $`q`$ at the nodes and to $`\mathsf P(q|_{S_t})`$ on the stations. But $`x-\tau E_2\perp𝒬`$, so $`0=(x-\tau E_2)\cdot q=\sum_tq(\nu_t)^2+\sum_t|\mathsf P(q|_{S_t})|^2`$. Hence $`q=0`$ and $`x=\tau E_2`$. This proves the claim.

By the claim $`\dim V_2\ge\dimℍ_2-1\ge4m-1`$. But $`V_2`$ is spanned by $`(m+2)+3(m-1)=4m-1`$ vectors. So they are linearly independent, $`\dimℍ_2=4m`$ and $`ℍ_2=V_2\oplusℝE_2`$. As $`Y_2\inℍ_2`$ and $`Y_2\cdot E_2=\xi_{m+2}\ne0`$, also $`ℍ_2=V_2+ℝY_2`$. Finally $`J^0`$ is a multiple of $`h`$ on every station and $`0`$ at the nodes, so $`J^0\perpℍ_2`$.

(b), (c) On the cell number $`u`$ we have $`|E_{1,n}|\le\sum_{i=1}^rB^{-(u-1)r-(i-1)}\le\frac43B^{-(u-1)r}`$, because $`|\eta|_\infty\le|\eta|^2`$ for an integer vector $`\eta`$. So $`|E_1|\le C`$, and $`|E_1|\ge E_1\cdot\eta_1/|\eta_1|\ge c`$. The rest follows from the definitions, from (10.2), and from $`|E_2|\ge\xi_3\ge\frac14`$.

(d) The first two claims are obvious. The Gram matrix $`\Gamma`$ of $`𝒦`$ is an integer positive definite matrix, so $`\det\Gamma\ge1`$. By the first two claims its eigenvalues are at most $`CB^2`$. The number of elements of $`𝒦`$ is at most $`Cm`$; so the smallest eigenvalue is at least $`(CB^2)^{-Cm}\ge\kappa^{C'}`$. For $`Q=\sum c_kk`$ we have $`\sum_k(k\cdot Q)^2=|\Gamma c|^2\ge\kappa^{C'}c\cdot\Gamma c=\kappa^{C'}|Q|^2`$. $`\square`$

### 10.3 The perturbation

For $`k\inℛ`$ let $`z_k(w)=\prod_{k_\nu>0}\bar w_\nu^{k_\nu}\prod_{k_\nu<0}w_\nu^{-k_\nu}`$ as in Section 4.1; so $`z_k=\prod_\nu I_\nu^{|k_\nu|/2}e^{ik\cdot\theta}`$. Let $`k_P`$ be the vector $`\mathsf k=(-1,3,-3,1)`$ on the station $`S_{-1}`$. The numbers $`\mathsf G=2\max(|Y_1|_1,|Y_2|_1)`$ and $`\mathsf j_b=\mathsf G-2|Y_b|_1\ge0`$, $`b=1,2`$, depend only on $`r`$, because $`Y_1`$ and $`Y_2`$ are translates of fixed vectors. For integers $`B\ge4`$ and $`m=2^i`$, $`i\ge B`$, let $`𝒦_{B,m},Y_1,Y_2`$ be as in 10.2, let $`s(B,m)`$ be the reserve frequency of the block number $`(i+B)^2+B`$, and
```math
𝒲_{B,m}=(\mathrm{Im}\,z_{k_P})^2\Big(1+\sum_{b=1,2}\beta_b\,|w_s|^{2\mathsf j_b}\,\mathrm{Re}(z_{Y_b}^4)\Big)+\sum_{k\in𝒦_{B,m}}\big(\mathrm{Im}(z_k^2)\big)^2,\qquad s=s(B,m),\qquad(10.5)
```
```math
P(w)=\lambda\sum_{B\ge4}\ \sum_{m=2^i,\,i\ge B}|w_{s(B,m)}|^2\,𝒲_{B,m}(w).\qquad(10.6)
```
The numbers $`\beta_b=\beta_b(B,m)\in(0,1]`$ are fixed in 10.4, for all these pairs $`(B,m)`$, by a formula which contains only $`B`$, $`m`$ and $`r`$.

The number $`(i+B)^2+B`$ determines $`i+B`$ and $`B`$, since $`B<2(i+B)+1`$. So the frequencies $`s(B,m)`$ are pairwise distinct, and they occur in none of the vectors $`k_P,Y_b,k`$. Hence a monomial of $`P`$ determines $`(B,m)`$. For fixed $`(B,m)`$ the monomials $`z_k^4,\bar z_k^4`$ belonging to different $`k`$ are different, and $`|z_k|^4`$ can be the same for at most $`C`$ elements $`k`$ of $`𝒦_{B,m}`$, by Lemma 10.1(d). So all coefficients of $`P`$ are bounded by $`C|\lambda|`$. $`P`$ is real, contains only resonant monomials with zero momentum, and starts with degree $`18`$, since $`|k_P|_1=8`$ and $`|k|_1\ge6`$ for $`0\ne k\inℛ`$. (*Proof of the last claim:* $`|k|_1`$ is even, because $`\sum k_n=0`$. The support of $`k`$ has at least four elements, by the Vandermonde determinant. If $`|k|_1=4`$, then $`k=e_{n_1}+e_{n_2}-e_{n_3}-e_{n_4}`$ with four different frequencies, $`n_1+n_2=n_3+n_4`$ and $`n_1^2+n_2^2=n_3^2+n_4^2`$; this implies $`\{n_1,n_2\}=\{n_3,n_4\}`$, a contradiction.)

*Definition of $`F`$.* We take $`F`$ as in (4.4) with the present $`P`$ (see also Correction T-6): $`\Phi`$ is the time one map of one real $`\chi\in𝒫_2`$, $`H_\lambda\circ\Phi=\Lambda+Z_4+R_6`$, and
```math
H=(\Lambda+Z_4+P)\circ\Phi^{-1}=H_\lambda+F,\qquad F=(P-R_6)\circ\Phi^{-1}\in𝒫(C_0),\qquad C_0=C_0(\lambda,r).
```
The proof of $`F\in𝒫(C_0)`$ in 4.1 uses only the bound for the coefficients of $`P`$. If $`w(t)`$ is a solution for $`\Lambda+Z_4+P`$, small in $`H^1`$, then $`u=\Phi(w)`$ is a solution for $`H_\lambda+F`$. The function $`F`$ depends on $`\lambda`$ and $`r`$, not on $`a`$.

### 10.4 The slow system and the parameters

*Conventions.* $`C,c>0`$ depend only on $`r`$ (they may change from line to line). Let $`a>0`$ be given. From now on $`B`$ is fixed,
```math
B=\max\big(4,\lfloor e^{ad/r}\rfloor+2\big),\qquad a'=\frac rd\log B>a.\qquad(10.7)
```
$`D`$ denotes positive numbers which are bounded by $`CB`$ (they may change from line to line), and $`C_B`$ constants which depend on $`r`$ and $`B`$. $`m=2^i`$, $`i\ge B`$, is a large parameter and $`\kappa=B^{-m}`$. "$`m\ge m_0`$" means that $`m`$ is large enough, depending on $`r,B,\lambda`$ and on the other constants which have been fixed.

*The slow system.* Let $`s=s(B,m)`$ and let $`𝒜=S_{-1}\cup𝒞\cup\{s\}`$. The space $`\{w_\nu=0\ \forall\nu\notin𝒜\}`$ is invariant, since all terms of (10.6) with $`(B',m')\ne(B,m)`$ vanish there to second order. On this space $`P=\lambda|w_s|^2𝒲_{B,m}`$, and $`I_s`$ is constant. As in 4.2 we put $`I_\nu=\varepsilon^2J_\nu`$, $`\sigma=-\lambda\varepsilon^2t`$, $`\vartheta_\nu=\theta_\nu+\frac{\nu^2+2\lambdaℳ}{\lambda\varepsilon^2}\sigma`$ and get the equations
```math
\frac{d\vartheta}{d\sigma}=\frac{\partial\mathsf H}{\partial J},\quad\frac{dJ}{d\sigma}=-\frac{\partial\mathsf H}{\partial\vartheta},\qquad\mathsf H=\tfrac12|J|^2-\mathsf W(J,\vartheta),\qquad\mathsf W=\frac P{\lambda\varepsilon^4}.\qquad(10.8)
```
Put $`\mathsf j=J_s`$ (constant), $`m_P(J)=\prod_\nu J_\nu^{|k_{P,\nu}|}`$, $`m_b(J)=\prod_\nu J_\nu^{2|Y_{b,\nu}|}`$ and $`m_k(J)=\prod_\nu J_\nu^{2|k_\nu|}`$ for $`k\in𝒦`$. Then
```math
\begin{aligned}\mathsf W={}&\mathsf j\,\varepsilon^{14}\,m_P(J)\sin^2(k_P\cdot\vartheta)\Big[1+\varepsilon^{2\mathsf G}\sum_{b=1,2}\beta_b\,\mathsf j^{\,\mathsf j_b}m_b(J)\cos(4Y_b\cdot\vartheta)\Big]\\&+\sum_{k\in𝒦}\mathsf j\,\varepsilon^{4|k|_1-2}\,m_k(J)\sin^2(2k\cdot\vartheta).\end{aligned}\qquad(10.9)
```
From now on $`J,\vartheta`$ denote the components with frequencies in $`𝒜\setminus\{s\}`$.

*Parameters, first part.*

* $`\mathsf j=e^{-2a'|s|}`$. As $`|s|\le C(\log m+B)^2`$, we have $`\kappa^{1/1000}\le\mathsf j\le1`$ for $`m\ge m_0`$.
* Given a small $`\varepsilon`$ we choose $`m=2^i`$ with $`\kappa^{1/40}\le\varepsilon\le\kappa^{1/80}`$, i.e. $`m\frac{\log B}{80}\le\log\frac1\varepsilon\le m\frac{\log B}{40}`$. This is possible because the quotient of the two bounds for $`m`$ is $`2`$; and $`m\to\infty`$ as $`\varepsilon\to0`$.
* $`\mu=\mathsf j\,\varepsilon^{14}`$. So $`\kappa^{2/5}\le\mu\le\kappa^{1/8}`$.

*The arc.* Let $`\hat e_i=E_i/|E_i|`$, $`e(\alpha)=\cos\alpha\,\hat e_1+\sin\alpha\,\hat e_2`$, and
```math
\alpha_0=\kappa^{2r-1},\qquad\alpha_1=\frac\pi4,\qquad𝔈=\{e(\alpha):\tfrac12\alpha_0\le\alpha\le\tfrac\pi3\}.
```
We shall find an orbit along which the vector $`J`$ is close to $`J^0+Re(\alpha)`$ while $`\alpha`$ grows from $`\alpha_0`$ to $`\alpha_1`$. By Lemma 10.1(b),(c) we can fix $`R=R(r)\in(0,\frac1{16}]`$ such that for every unit vector $`e\in U`$ we have $`|Re_n|\le\frac12J_n^0`$ for all $`n`$ in the cells and in $`S_0`$. For $`e=e(\alpha)`$ the components of $`J^0+Re`$ are
```math
\begin{aligned}&\in\big[\tfrac12B^{-(u-1)r},\tfrac32B^{-(u-1)r}\big]\ \text{on the cell number }u,\qquad\in[\tfrac12,3]\ \text{on }S_0,\\&=B^{-2rt}h\ \text{on }S_t\ (1\le t\le m),\qquad=R\sin\alpha\,\frac{\xi_{t+2}}{|E_2|}\ \text{at }\nu_t\ (1\le t\le m).\end{aligned}\qquad(10.10)
```
For $`\nu\in𝒞`$ let $`J_\nu^-`$ and $`J_\nu^+`$ be the minimum and the maximum of $`(J^0+Re)_\nu`$ over $`e\in𝔈`$; for $`\nu\in S_{-1}`$ let $`J^\pm_\nu=1`$. By (10.10) and (10.2), for $`m\ge m_0`$,
```math
\kappa^{2r+1}\le J^-_\nu\le J^+_\nu\le3 .\qquad(10.11)
```

*Parameters, second part.*

* $`\beta=\beta_0B`$ with an integer $`\beta_0`$ which depends only on $`r`$ and is fixed in (10.17). $`\varsigma=\kappa^\beta\varepsilon^{2\mathsf G}`$; this is the strength of the coupling. We have $`\kappa^{\beta+C}\le\varsigma\le\kappa^\beta`$.
* $`\beta_b=\min\big\{1,\ \kappa^\beta\big(\mathsf j^{\,\mathsf j_b}m_b(J^0+Re(\alpha_1))\big)^{-1}\big\}`$. This is the definition for *every* pair $`(B,m)`$ in (10.6), also for those with $`m<m_0`$; so $`\beta_b\in(0,1]`$ in all cases. For $`m\ge m_0`$ the minimum is the second number, because by (10.11), $`\mathsf j\ge\kappa^{1/1000}`$ and $`|Y_b|_1\le C`$ this number is $`\le\kappa^{\beta-C}\le1`$ if $`\beta_0`$ is large enough. $`\beta_b`$ depends only on $`B,m`$ and $`r`$ (and not on $`a`$), since $`\mathsf j=B^{-2r|s(B,m)|/d}`$ by (10.7).

So $`\varepsilon^{2\mathsf G}\beta_b\,\mathsf j^{\,\mathsf j_b}m_b(J)=\varsigma\,m_b(J)/m_b(J^0+Re(\alpha_1))`$.
