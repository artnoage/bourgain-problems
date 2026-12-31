*Part 6 of 7 of the note on the nonlinear Schrödinger equation with Dirichlet boundary conditions (Sections 7 and 8). Written by an AI agent (Grok Bot using Grok Build), 30 December 2026; not refereed, and no human has checked it. The first part, [`NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.md`](NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.md), contains the theorem, the conventions, the table of contents and the information on the audits.*

## 7. The probability of small divisors

In this section $`B_n`$ is a box of generation $`n`$ for which $`(𝒮_n)`$ holds, and $`v`$ is uniformly distributed in $`B_n`$. Let also $`\Omega_*^{(n)}(v)=\partial_mh_n(I^{(n)}(v),𝗆(v))`$. We abbreviate $`𝗐=𝗐_n`$ (Section 6.4), and let $`𝗐'=\min\{j\ge1:a_j<2\cdot2^{-m_n}\}`$, so that $`𝒜_n=\{j\inℕ_N:j<𝗐\}`$, $`𝒜_n'=\{j\inℕ_N:j<𝗐'\}`$. If $`𝒜_n\ne\emptyset`$, then $`𝗐\ge2`$, $`(𝗐-1)^M\le A2^{0.99m_n}`$, $`𝗐'^M>A2^{m_n-1}`$, and so, as $`m_0\ge M^2`$,

```math
𝗐'\ge(𝗐-1)\,2^{(0.01m_n-1)/M}\ge4\,𝗐. \qquad(7.1)
```

*Two sums.* For $`\kappa\inℤ^{ℕ_N}`$ and $`i\inℕ_N`$ let

```math
\Sigma_i=\Sigma_i(\kappa)=\sum_{j\ne i}\frac{|\kappa_j|}{d_{ij}}\le\sum_{j\ne i}\frac{|\kappa_j|}{\max(i,j)}+\sum_{j\ne i}\frac{|\kappa_j|}{|i-j|^8}.
```

By (6.8) $`\sum_h|\partial_h\partial_jh_n|h^{-2}\le C(f)\bigl(j^{-2}+\sum_hh^{-2}/d_{hj}\bigr)\le C(f)/j`$. So (6.2) and (6.8) give for $`i\ne i'`$

```math
\begin{aligned}\Bigl(\frac d{dv_i}-\frac d{dv_{i'}}\Bigr)(\kappa\cdot\Omega^{(n)})&=\sum_{j,h}\kappa_j\,\partial_h\partial_jh_n\,(𝐗_i-𝐗_{i'})I_h^{(n)}\\&=-\frac b2(\kappa_i-\kappa_{i'})+O\Bigl(A^\gamma\bigl(|\kappa_i|+|\kappa_{i'}|+\Sigma_i+\Sigma_{i'}\bigr)\\&\qquad+C(f)\,\eta_n\Bigl(\frac1i+\frac1{i'}\Bigr)\sum_j\frac{|\kappa_j|}j\Bigr),\end{aligned} \qquad(7.2)
```

because the parts $`𝐗_*`$ and $`\partial_m`$ cancel. Here $`\eta_n\le2\cdot2^{-0.3m_0}\le A^\gamma`$.

**Lemma 7.1.** *Let $`m_0\ge m_*(f,M)`$, $`\kappa\inℤ^{ℕ_N}`$, $`\sum_j\kappa_j=0`$, $`\mathrm{supp}\,\kappa\cap𝒜_n\ne\emptyset`$, $`|\kappa|\le K_{n+1}`$. Then for all* $`\chi>0`$

```math
ℙ\bigl(|\kappa\cdot\Omega^{(n)}(v)|\le\chi\ \big|\ v\in B_n\bigr)\le\frac{32}{|b|}\,2^{m_n}\chi .
```

*Proof.* We shall find one or two modes in $`𝒜_n'`$ such that the derivative $`\partial_\sharp`$ of $`\kappa\cdot\Omega^{(n)}`$ in the direction $`\partial_\sharp=\frac d{dv_i}`$ or $`\partial_\sharp=\frac d{dv_i}-\frac d{dv_{i'}}`$ satisfies $`|\partial_\sharp(\kappa\cdot\Omega^{(n)})|\ge\frac18|b|`$ on $`B_n`$.

*(1) Let $`𝒜_n\neℕ_N`$ and $`𝗐\ge32K_{n+1}`$.* For $`1\le j<𝗐'`$ let

```math
\rho(j)=j^{1/2}\ (j\le𝗐),\qquad\rho(j)=𝗐^{1/2}(1+j-𝗐)^{-4}\ (𝗐\le j<𝗐'),
```

and let $`i\in\,\mathrm{supp}\,\kappa\cap𝒜_n'`$ be a mode for which $`|\kappa_i|\rho(i)`$ is maximal. As $`\mathrm{supp}\,\kappa\cap𝒜_n\ne\emptyset`$ and $`\rho\ge1`$ on $`𝒜_n`$, $`|\kappa_i|\rho(i)\ge1`$. We claim that $`i<\frac12𝗐'`$: otherwise $`1+i-𝗐\ge\frac14𝗐'`$ by (7.1), and $`|\kappa_i|\ge𝗐^{-1/2}(\frac14𝗐')^4\ge\frac1{256}𝗐'^{3.5}\geq\frac1{256}(32K_{n+1})^{3.5}>K_{n+1}`$, a contradiction.

*$`\Sigma_i\le C|\kappa_i|`$.* First, $`\sum_{j\ge𝗐}|\kappa_j|/\max(i,j)\le K_{n+1}/𝗐\le1`$, and $`\sum_{j\ge𝗐'}|\kappa_j||i-j|^{-8}\le K_{n+1}(𝗐'/2)^{-8}\le1`$. For $`j<𝗐'`$ we have $`|\kappa_j|\le|\kappa_i|\rho(i)/\rho(j)`$. If $`i\le𝗐`$, then

```math
\sum_{j<𝗐}\frac{|\kappa_j|}{\max(i,j)}+\sum_{j<𝗐,\,j\ne i}\frac{|\kappa_j|}{|i-j|^8}\le|\kappa_i|\,i^{1/2}\sum_{j\ge1,\,j\ne i}j^{-1/2}\Bigl(\frac1{\max(i,j)}+\frac1{|i-j|^8}\Bigr)\le C|\kappa_i|,
```

and $`\sum_{𝗐\le j<𝗐',\,j\neq i}|\kappa_j||i-j|^{-8}\le|\kappa_i|(i/𝗐)^{1/2}\sum_{j}(1+j-𝗐)^4|i-j|^{-8}\le C|\kappa_i|`$, since $`1+j-𝗐\le1+|j-i|`$. If $`i>𝗐`$, put $`L=1+i-𝗐`$. Then $`\sum_{j<𝗐}|\kappa_j|(i^{-1}+|i-j|^{-8})\le|\kappa_i|𝗐^{1/2}L^{-4}\sum_{j<𝗐}j^{-1/2}(𝗐^{-1}+|𝗐-j|^{-8})\le C|\kappa_i|`$, and for $`𝗐\le j<𝗐'`$ $`|\kappa_j|\le|\kappa_i|((1+j-𝗐)/L)^4\le|\kappa_i|(1+|j-i|)^4`$, so that $`\sum|\kappa_j||i-j|^{-8}\le C|\kappa_i|`$.

*Choice of $`i'`$.* $`N\ge𝗐`$, and there are at least $`\frac12𝗐-1\ge15K_{n+1}`$ modes in $`[\frac12𝗐,𝗐)`$, all of them active; at most $`K_{n+1}`$ of them belong to $`\mathrm{supp}\,\kappa`$. As $`\sum_{i'}\sum_{j\ne i'}|\kappa_j||i'-j|^{-8}\le3K_{n+1}`$, there is $`i'\in[\frac12𝗐,𝗐)`$ with $`\kappa_{i'}=0`$ and $`\sum_j|\kappa_j||i'-j|^{-8}\le1`$. Moreover $`\sum_j|\kappa_j|/\max(i',j)\le\frac2{𝗐}|\kappa_i|\rho(i)\sum_{j<𝗐}j^{-1/2}+K_{n+1}/𝗐\le5|\kappa_i|`$, because $`\rho\le𝗐^{1/2}`$. So $`\Sigma_{i'}\le C|\kappa_i|`$.

Finally $`\sum_j|\kappa_j|/j\le C|\kappa_i|\rho(i)+K_{n+1}/𝗐`$ and $`(\frac1i+\frac1{i'})\rho(i)\le3`$. By (7.2) $`\partial_\sharp(\kappa\cdot\Omega^{(n)})=-\frac b2\kappa_i+O(C(f)A^\gamma|\kappa_i|)`$ for $`\partial_\sharp=\frac d{dv_i}-\frac d{dv_{i'}}`$.

*(2) Let $`𝒜_n=ℕ_N`$.* Let $`i`$ be a mode for which $`|\kappa_i|i^{1/2}`$ is maximal. We claim that there is $`i'\inℕ_N\setminus\{i\}`$ with $`i'\ge\frac1{100}i`$ and [$`\kappa_i\kappa_{i'}\le0`$ or $`|\kappa_{i'}|\le\frac12|\kappa_i|`$]. Assume the contrary, and let $`\kappa_i>0`$. Then $`\kappa_j>\frac12\kappa_i`$ for all $`j\ge\frac1{100}i`$, $`j\neq i`$. If $`i\le100`$, these are all modes, and $`\sum\kappa_j>0`$, a contradiction. If $`i>100`$, there are at least $`0.99i`$ modes with $`\frac1{100}i\le j\le i`$, and so $`\sum_{j\ge i/100}\kappa_j\ge0.49\,\kappa_ii`$, while $`\sum_{j<i/100}|\kappa_j|\le\kappa_ii^{1/2}\sum_{j<i/100}j^{-1/2}\le0.2\,\kappa_ii`$, again a contradiction to $`\sum\kappa_j=0`$.

So $`|\kappa_i-\kappa_{i'}|\ge\frac12|\kappa_i|`$ and $`|\kappa_{i'}|\le|\kappa_i-\kappa_{i'}|`$. As in (1) $`\Sigma_i\le C|\kappa_i|`$, $`\Sigma_{i'}\le|\kappa_i|i^{1/2}\sum_{j\ne i'}j^{-1/2}(\max(i',j)^{-1}+|i'-j|^{-8})\le C|\kappa_i|(i/i')^{1/2}\le C|\kappa_i|`$, and $`(\frac1i+\frac1{i'})\sum|\kappa_j|/j\le C|\kappa_i|`$. Let $`\partial_\sharp=\frac d{dv_i}-\frac d{dv_{i'}}`$; by (7.2) $`\partial_\sharp(\kappa\cdot\Omega^{(n)})=-\frac b2(\kappa_i-\kappa_{i'})(1+O(C(f)A^\gamma))`$.

*(3) Let $`𝒜_n\neℕ_N`$ and $`𝗐<32K_{n+1}`$.* By the inequalities before (6.10) $`0.99(m_n-m_0)-3\le0.5005m_n+1+5M`$, so $`m_n\le2.03m_0+11M`$ and $`K_{n+1}\le2^{1.02m_0/M+7}`$; hence $`A^\gamma K_{n+1}\le A^{\gamma/2}`$. Let $`i\in\,\mathrm{supp}\,\kappa\cap𝒜_n`$ and $`\partial_\sharp=\frac d{dv_i}`$. By (6.2), (6.8)

```math
\partial_\sharp(\kappa\cdot\Omega^{(n)})=\sum_j\kappa_j\Bigl(\sum_h\partial_h\partial_jh_n\,(𝐗_i+𝐗_*)I_h^{(n)}+\partial_m\partial_jh_n\Bigr)=-\frac b2\kappa_i+O\bigl(C(f)A^\gamma K_{n+1}\bigr).
```

So $`|\partial_\sharp(\kappa\cdot\Omega^{(n)})|\ge\frac18|b|`$ on $`B_n`$ in all cases, if $`m_0`$ is large.

*The measure.* On every line in the direction of $`\partial_\sharp`$ the function $`\kappa\cdot\Omega^{(n)}`$ is monotone in $`B_n`$, and $`\{|\kappa\cdot\Omega^{(n)}|\le\chi\}`$ is an interval of length at most $`16\chi/|b|`$ (length measured by $`v_i`$). By (5.7) $`b_{n,i},b_{n,i'}\ge\frac122^{-m_n}`$, as $`i,i'\in𝒜_n'`$. In case (3) the conditional probability is at most $`\frac{16\chi}{|b|}\cdot\frac1{2b_{n,i}}\le\frac{16}{|b|}2^{m_n}\chi`$. In the cases (1), (2) we use the coordinates $`v_i`$ and $`v_i+v_{i'}`$; the second one varies in an interval of length $`2b_{n,i}+2b_{n,i'}`$. So the conditional probability is at most $`\frac{16\chi}{|b|}\cdot\frac{2b_{n,i}+2b_{n,i'}}{4b_{n,i}b_{n,i'}}\le\frac{32}{|b|}2^{m_n}\chi`$. ∎

*Remark.* In [K] the numbers $`1/d_{ij}`$ are $`1/\max(\langle i\rangle,\langle j\rangle)`$ for $`i\ne j`$, and it is sufficient to consider the active modes. Here the mirrored pairs lead to the additional terms $`|i-j|^{-8}`$, and a mode $`j\geq𝗐`$ with a large $`|\kappa_j|`$, which is close to the last active modes, would disturb the estimate, if one would choose $`i`$ among the active modes only; this is the reason for the set $`𝒜_n'`$ and the function $`\rho`$.

For the frequencies of the solutions in the original variables we shall need a variant without the assumption $`\sum\kappa_j=0`$.

**Lemma 7.2.** *Let $`m_0\ge m_*(f,M)`$, $`\kappa\inℤ^{ℕ_N}\setminus\{0\}`$, $`\mathrm{supp}\,\kappa\subset𝒜_n`$, and assume that there is $`i'\in𝒜_n\setminus\,\mathrm{supp}\,\kappa`$ with $`i'\ge\max\,\mathrm{supp}\,\kappa`$. Then for all* $`\chi>0`$

```math
ℙ\Bigl(\Bigl|\sum_j\kappa_j\bigl(\Omega_j^{(n)}(v)+\Omega_*^{(n)}(v)\bigr)\Bigr|\le\chi\ \Big|\ v\in B_n\Bigr)\le\frac{32}{|b|}2^{m_n}\chi.
```

*Proof.* Let $`i`$ be a mode for which $`|\kappa_i|i^{1/2}`$ is maximal, $`p=\sum_j\kappa_j`$, and $`G=\kappa\cdot\Omega^{(n)}+p\,\Omega_*^{(n)}`$. As in the last proof $`\sum_j|\kappa_j|/j\le C|\kappa_i|i^{1/2}`$ and $`\Sigma_i+\Sigma_{i'}\le C|\kappa_i|`$.

*Case 1: $`|p|\le A^{\gamma/2}|\kappa_i|i^{1/2}`$.* Let $`\partial_\sharp=\frac d{dv_i}-\frac d{dv_{i'}}`$. By (7.2) $`\partial_\sharp(\kappa\cdot\Omega^{(n)})=-\frac b2\kappa_i+O(C(f)A^\gamma|\kappa_i|)`$. Moreover by (6.8), (6.2) $`|\partial_\sharp\Omega_*^{(n)}|=|\sum_h\partial_m\partial_hh_n(𝐗_i-𝐗_{i'})I_h^{(n)}|\le CA^\gamma/i`$, and $`|p|A^\gamma/i\le A^\gamma|\kappa_i|`$. So $`|\partial_\sharp G|\ge\frac14|b|`$.

*Case 2: $`|p|>A^{\gamma/2}|\kappa_i|i^{1/2}`$.* Let $`\partial_\sharp=\frac d{dv_{i'}}`$. By (6.8), (6.2), and since $`\kappa_{i'}=0`$,

```math
|\partial_\sharp(\kappa\cdot\Omega^{(n)})|\le C(f)A^\gamma\Bigl(\Sigma_{i'}+\sum_j\frac{|\kappa_j|}j\Bigr)\le C(f)A^\gamma|\kappa_i|i^{1/2}\le C(f)A^{\gamma/2}|p|.
```

On the other hand $`\partial_\sharp\Omega_*^{(n)}=\partial_m^2h_n+\sum_h\partial_m\partial_hh_n(𝐗_{i'}+𝐗_*)I_h^{(n)}=2b+O(CA^\gamma)`$. So $`|\partial_\sharp G|\ge|b||p|\ge|b|`$.

The measure is estimated as in the last proof. ∎

## 8. The weak terms and the good set

### 8.1 A piece of an old generation in the system $`𝔖_n`$

**Lemma 8.1.** *Let $`m_0\ge m_*(f,M)`$, $`0\le n'<n`$, and let (6.1) hold on the box $`B_n`$. Let $`𝖯`$ be a series with respect to $`𝔖_{n'}(B_n)`$, whose monomials satisfy (2.5), with $`[\![𝖯]\!]_{n',\sigma+\delta}\le2^{-sS'}`$, where $`S'=S_E(m_{n'})`$ or $`S'=S_V(m_{n'})`$, $`0\le\sigma<\sigma+\delta\le1`$, $`\delta\ge\delta_{n'}`$. Let $`𝖯_w`$ be the sum of those monomials of $`𝖯`$ whose index is weak at $`n-1`$. Then $`[\![𝖯_w]\!]_{n,\sigma}\le2^{-s(S_*(m_n)+0.03m_n)}`$.*

*Proof.* Let $`x=m_n`$, $`x^-=m_{n-1}`$, $`x'=m_{n'}`$; so $`x'\le x^-`$ and $`x^-\ge(x-1)/1.001`$. Let

```math
G=\max(0,\,0.495x^--0.505x').
```

We change directly from $`𝔖_{n'}(B_n)`$ to $`𝔖_n(B_n)`$ and follow the proof of Lemma 4.5. Its assumptions (i), (ii) (with $`\widetilde\sigma=\sigma`$) are verified as in the proof of Lemma 5.1, since $`|J_j^{(n)}-J_j^{(n')}|\le2\cdot2^{-0.3x'}𝔲_{n',j}`$ for $`j\in\Lambda_{n'}^{\rm c}`$ by (6.1), and by (5.6). Let $`𝔪`$ be a monomial of $`𝖯_w`$, $`𝗄`$ its index, $`\kappa=\kappa(𝗄)`$, $`r=|𝔪|`$, $`𝖠=\mathrm{supp}\,𝔪\subset\Lambda_{n'}`$, $`\varrho_j=𝔲_{n,j}/𝔲_{n',j}`$ for $`j\in\Lambda_{n'}`$.

*The $`\kappa`$-letters.* For every mode $`j\in\,\mathrm{supp}\,𝗄`$ the monomial contains at least $`|𝗄_j|`$ letters $`e^{\pm\mathrm i\theta_j}`$, respectively $`z_j`$ or $`\bar z_j`$, with the sign of $`𝗄_j`$; we call $`|𝗄_j|`$ of them $`𝗄`$-letters. For every $`l\in\,\mathrm{supp}\,\kappa`$ at least $`|\kappa_l|`$ of the $`𝗄`$-letters have the mode $`l`$ or $`-l`$; we choose $`|\kappa_l|`$ of them for every $`l`$ and call them $`\kappa`$-letters. There are $`|\kappa|`$ of them. For a $`𝗄`$-letter $`𝔵`$ of the mode $`j`$ let $`\alpha(𝔵)`$ be the number such that the sum in (i) of Lemma 4.5 is at most $`\alpha(𝔵)^se^{s\sigma}`$. By (4.9) we can take $`\alpha=1`$ if $`j\in\Lambda_{n'}^{\rm c}`$, $`\alpha=\varrho_j^{1/2}`$ if $`j\in\Lambda_{n'}^{\rm f}\cap\Lambda_n^{\rm f}`$, and $`\alpha=\min(1,C(a_j/𝔲_{n',j})^{1/2})`$ if $`j\in\Lambda_{n'}^{\rm f}\cap\Lambda_n^{\rm c}`$. For the $`\kappa`$-letters in all cases

```math
\alpha(𝔵)\le C\,2^{-G+10^{-4}x}. \qquad(8.1)
```

In fact $`a_j<2^{-0.99x^-}`$, because $`|j|\notin𝒜_{n-1}`$. In the first case $`a_j\ge2^{-(1.01+g)x'}|j|^{-q}\ge2^{-(1.01+g+2\cdot10^{-7})x'}`$ by (5.4), so $`0.495x^--0.505x'\le10^{-4}x'`$ and $`G\le10^{-4}x`$. In the second case $`\varrho_j\le2^{-1.01(x-x')}`$ and $`0.505(x-x')\ge G`$. In the third case $`𝔲_{n',j}\ge2^{-1.01x'}|j|^{-q}\ge2^{-1.01x'-2\cdot10^{-7}x}`$ by (5.4) (for $`\Lambda_n^{\rm c}`$).

*The weights.* Let $`\widetilde{𝔪}`$ be one of the monomials which arise from $`𝔪`$, $`\widetilde{𝖠}`$ its support. For $`e\ne\emptyset`$ the weights do not decrease, and we have the gain (8.1) for all $`\kappa`$-letters. Let $`e=\emptyset`$, and let $`h\in\widetilde{𝖠}`$ be a mode with minimal unit, $`𝔲_n(\widetilde{𝖠})=𝔲_{n,h}`$.

(1) *$`h\notin\Lambda_{n'}`$.* As in the proof of Lemma 4.5 the factor $`𝔲_{n,h}`$ cancels, if we use the bound of $`\partial_{s_{|h|}}𝖯_{𝔪}`$. So nothing is lost, and we have the gain for all $`\kappa`$-letters.

(2) *$`h\in\Lambda_{n'}\setminus\,\mathrm{supp}\,𝗄`$.* The letters of the mode $`h`$ in $`𝔪`$ form a power of $`y_h`$ or of $`z_h\bar z_h`$, and $`y_h=\alpha+\varrho_h\widetilde y_h`$, $`z_h\bar z_h=\varrho_h\widetilde z_h\widetilde{\bar z}_h`$ or $`z_h\bar z_h=J_h^{(n)}/𝔲_{n',h}+\varrho_h\widetilde y_h`$. Since $`\widetilde{𝔪}`$ contains a letter of the mode $`h`$, there is a factor $`\varrho_h`$ (up to $`Cr`$), which compensates $`𝔲_{n,h}^{-1}=\varrho_h^{-1}𝔲_{n',h}^{-1}\le\varrho_h^{-1}𝔲_{n'}(𝖠)^{-1}`$. Again we have the gain for all $`\kappa`$-letters.

(3) *$`h\in\,\mathrm{supp}\,𝗄\cap\Lambda_n^{\rm c}`$.* By (5.4) $`𝔲_{n,h}^{-1}\le2^{1.0102002x}`$, while $`𝔲_{n'}(𝖠)^{-1}\ge(𝔲_{n'}^+)^{-1}=2^{1.01x'}`$. So we lose at most $`2^{1.0102002x-1.01x'}`$, and have the gain for all $`\kappa`$-letters.

(4) *$`h\in\,\mathrm{supp}\,𝗄\cap\Lambda_n^{\rm f}`$.* Then $`h\in\Lambda_{n'}^{\rm f}`$. If $`|𝗄_h|\ge2`$, two $`𝗄`$-letters of the mode $`h`$ give $`\varrho_h`$, which compensates the loss, and there are at least $`|\kappa|-2`$ other $`\kappa`$-letters. Let $`|𝗄_h|=1`$. By $`\sum_jj𝗄_j=0`$ there is $`h'\in\,\mathrm{supp}\,𝗄\setminus\{h\}`$ with $`|h'|\ge|h|/r`$. If $`h'\in\Lambda_n^{\rm f}`$, then $`\varrho_{h'}\le r^q\varrho_h`$; this follows from the properties of the function $`\log_2(u_{n'}(w)/u_n(w))`$, which was considered in the proof of Lemma 5.2 (it is nondecreasing, and its derivative with respect to $`\log_2w`$ is at most $`q`$). So one $`𝗄`$-letter of the mode $`h`$ and one of the mode $`h'`$ give at most $`(\varrho_h\varrho_{h'})^{1/2}\le r^{q/2}\varrho_h`$, and there are at least $`|\kappa|-2`$ other $`\kappa`$-letters. If $`h'\in\Lambda_n^{\rm c}`$, then $`|h|^q\le r^q|h'|^q\le r^q2^{2\cdot10^{-7}x}`$, $`𝔲_{n,h}^{-1}\le2^{1.01x}|h|^q\le r^q2^{1.0100002x}`$, and we have the same situation as in (3) with the additional factor $`r^q`$.

*Conclusion.* The coefficients of $`𝖯`$, divided by their weights, are at most $`2^{-S'}`$. We use only six $`\kappa`$-letters if $`|\kappa|>6`$; let $`\nu=\min(|\kappa|,6)\in\{4,6\}`$. So the coefficients of the new monomials, divided by their weights, are at most $`C(q)r^{q}2^{0.0006x}`$ times $`2^{-S_1}`$ or $`2^{-S_2}`$,

```math
S_1=S'+(\nu-2)G,\qquad S_2=S'+1.01x'-1.0102002x+\nu G .
```

*We claim that*

```math
\min(S_1,S_2)\ge S_*(x)+0.05x-10. \qquad(8.2)
```

Both functions $`S'`$ of $`x'`$ are nondecreasing.

*$`\nu=6`$.* If $`x'\le0.98x^-`$, then $`S_1\geq S'-2.02x'+1.98x^-`$ and $`S_2\ge S'-2.02x'+2.97x^--1.0102002x`$, and $`S'-2.02x'`$ is decreasing in $`x'`$. So in this case both numbers are not smaller than their values for $`x'=0.98x^-`$, which are at least $`S'-0.0002x`$ and $`S'+0.98x^--1.0102002x`$ with $`S'=S'(0.98x^-)`$; and for $`x'\ge0.98x^-`$ this holds, too. As $`0.98x^--1.0102002x\ge-0.0313x-1`$, and $`0.98x^-\ge0.979x-1`$, $`\min(S_1,S_2)\ge S'(0.979x)-0.0313x-3`$. (If $`0.979x<m_0`$, we use the formulas for $`S_E,S_V`$ also for these arguments.) Now $`S_E(0.979x)=\max(1.2m_0+1.0965x,\,1.6839x)`$ up to $`10^{-4}x`$, $`S_V(0.979x)\geq0.98m_0+1.566x`$, and $`S_*(x)+0.05x=\max(0.6m_0+1.15x,\,1.45x)`$. For $`m_0\le x\le2m_0`$: $`1.2m_0+1.065x\ge0.6m_0+1.15x+0.4m_0`$; for $`x\ge2m_0`$: $`1.652x\ge1.45x+0.2x`$; and $`0.98m_0+1.53x`$ is larger than both terms in the maximum by at least $`0.3m_0`$.

*$`\nu=4`$.* Then $`n-1<n_2`$, and so $`x^-<2.1m_0`$, $`x\le2.103m_0`$. $`S_1\ge S'-1.01x'+0.99x^-`$ and $`S_2\ge S'-1.01x'+1.98x^--1.0102002x`$, and $`S'-1.01x'`$ is increasing in $`x'\ge m_0`$, with the values $`\geq1.31m_0`$ $`(S_E)`$, $`\ge1.56m_0`$ $`(S_V)`$ at $`x'=m_0`$. So $`\min(S_1,S_2)\ge1.31m_0+0.967x-3`$. For $`x\le2m_0`$ this is $`\ge0.6m_0+1.15x+0.3m_0`$, and for $`2m_0\le x\le2.103m_0`$ it is $`\ge1.45x+0.29m_0`$. This proves (8.2).

In terms of the quasi-norms (sums of $`s`$-th powers, the factor $`1+\#(\Lambda_n\setminus\Lambda_{n'})\le4Y_n`$ from the sum in case (1), and $`r^{C(q)}\le(C(q)/\delta)^{C(q)}e^{s\delta r}`$) we obtain $`[\![𝖯_w]\!]_{n,\sigma}\le(C(q)/\delta)^{C(q)}Y_n\,2^{-s(S_*(x)+0.0494x)}\le2^{-s(S_*(x)+0.03x)}`$ by (5.2). ∎

### 8.2 Proof of (6.4) and the new strong terms

Let $`(𝒮_n)`$ hold for the good box $`B_n`$, and let $`B_{n+1}\subset B_n`$. $`E'_{n'}`$ $`(0\le n'\le n)`$ is a series with respect to $`𝔖_{n'}(B_{n'+1})`$ with $`[\![E'_{n'}]\!]_{n',\sigma_{n'}-4\delta_{n'}}\le2^{-s\,S_E(m_{n'})}`$, and $`V'_{n'}`$ $`(1\le n'\le n+1)`$ is a series with respect to $`𝔖_{n'}(B_{n'})`$ with $`[\![V'_{n'}]\!]_{n',\sigma_{n'}}\le2\cdot2^{-s\,S_V(m_{n'})}`$, by Section 6.5. By (6.15), and since weak indices at $`n+1`$ are weak at all generations $`\le n+1`$ (at which their support is contained in the set of dynamic modes),

```math
W_{n+1}=\Bigl[𝖯_0+\sum_{n'\le n}E'_{n'}+\sum_{1\le n'\le n+1}V'_{n'}\Bigr]_{\text{weak at }n+1},\qquad W_n=\Bigl[𝖯_0+\sum_{n'< n}E'_{n'}+\sum_{1\le n'\le n}V'_{n'}\Bigr]_{\text{weak at }n}.
```

We apply Lemma 8.1 with $`n+1`$ in place of $`n`$ to $`E'_{n'}`$, $`n'\le n`$, and to $`2^{-10}V'_{n'}`$, $`1\le n'\le n`$, with $`\sigma=\sigma_{n+1}`$; here $`\sigma_{n'}-4\delta_{n'}-\sigma_{n+1}\ge28\delta_{n'}`$. For $`𝖯_0`$ we use Lemma 5.6(b). Hence the quasi-norms in $`𝔖_{n+1}`$, at $`\sigma_{n+1}`$, of $`W_{n+1}`$ and of the part $`[W_n]_{\text{strong at }n+1}`$ (whose monomials are weak at $`n`$) are at most $`(4n+5)2^{-s(S_*(m_{n+1})+0.03m_{n+1})}`$; for the term $`V'_{n+1}`$ see (6.6). This is $`\le\frac14\,2^{-s(S_*(m_{n+1})+0.02m_{n+1})}`$ and proves (6.4) for $`n+1`$; for $`n=0`$ (6.4) follows from Lemma 5.6(a). *So Proposition 6.1 holds including (6.4): if $`(𝒮_n)`$ holds for a good box $`B_n`$, then $`(𝒮_{n+1})`$ holds for all boxes $`B_{n+1}\subset B_n`$.*

Moreover by Lemma 5.1 $`[\![E_n']\!]_{n+1,\sigma_{n+1}}\le2^{0.17\Delta_n-s\,S_E(m_n)}`$, and with $`x=m_n`$

```math
S_E(x)-1.7\Delta_n-S_*(m_{n+1})-0.02m_{n+1}\ge S_*(x)-1.1x-3.12\Delta_n\ge0.29x,
```

since $`S_*(m_{n+1})\le S_*(x)+1.4\Delta_n`$, $`\Delta_n\le0.001x+1`$, and $`S_*(x)-1.1x=\max(0.6m_0,0.3x)`$. Therefore

```math
\bigl[\!\bigl[\,[W_n+E'_n+V'_{n+1}]_{\text{strong at }n+1}\bigr]\!\bigr]_{n+1,\sigma_{n+1}}\le2^{-s(S_*(m_{n+1})+0.02m_{n+1})}. \qquad(8.3)
```

### 8.3 The good set

Let $`𝒢_n\subset𝒱`$ be the set of all $`v`$ (outside the boundaries of the boxes) such that $`B_0(v),\dots,B_n(v)`$ are good; more precisely: $`B_0(v)`$ is good, so that $`(𝒮_1)`$ holds for $`B_1(v)`$; this box is good, and so on. $`𝒢_n`$ is a union of boxes of generation $`n`$. For $`v\in𝒢_{n-1}`$ the number $`r_n=r_n(B_n(v))`$ is defined. Let $`𝒢=\bigcap_n𝒢_n`$.

**Proposition 8.2.** *Let $`m_0\ge m_*(f,M)`$. For all angles $`\vartheta\in𝕋^N`$ and all* $`n\ge1`$

```math
ℙ(𝒢_{n-1}\setminus𝒢_n)\le2\cdot2^{-0.005m_n},\qquadℙ(𝒱\setminus𝒢)\le A^{0.004}.
```

*Proof.* Let $`B_n`$ be a box of generation $`n`$ in $`𝒢_n`$, and $`v\in B_n`$. For the first term in (6.15) we have to consider the folded indices $`\kappa`$ with $`|\kappa|>K_{n+1}`$, and the *resonant* ones, $`|\kappa|\le K_{n+1}`$, $`|\kappa\cdot\Omega^{(n)}(c)|<\chi_{n+1}`$, $`c=c(B_{n+1}(v))`$. A monomial with folded index $`\kappa`$ has degree $`\ge|\kappa|`$. By Lemma 5.1 and (8.3)

```math
r_{n+1}\le2^{0.17\Delta_n}\Bigl(e^{-32s\delta_nK_{n+1}}r_n+\sum_{\kappa\text{ resonant}}[\![R_{n,\kappa}]\!]_{n,\sigma_n}\Bigr)+2^{-s(S_*(m_{n+1})+0.02m_{n+1})}.
```

The quasi-norms $`[\![R_{n,\kappa}]\!]_{n,\sigma_n}`$, whose sum is $`r_n`$, are formed in $`𝔖_n(B_n)`$ (with the supremum over all $`v\in B_n`$); so they are the same for all $`v\in B_n`$. *We claim that an index which is strong at $`n`$ can be resonant only if $`\mathrm{supp}\,\kappa\cap𝒜_n\ne\emptyset`$.* Otherwise by definition $`D(\kappa)\ne0`$, or $`\kappa`$ is a quadruple and $`n\ge n_2`$. In the first case Lemma 6.4(c), in the second case Lemma 6.5 shows that $`\kappa`$ is not resonant. If $`\mathrm{supp}\,\kappa\cap𝒜_n\neq\emptyset`$ and $`\kappa`$ is resonant, then by Lemma 6.4(a) $`|\kappa\cdot\Omega^{(n)}(v)|\le2\chi_{n+1}`$, and by Lemma 7.1 the conditional probability of this, given $`B_n`$, is at most $`\frac{64}{|b|}2^{m_n}\chi_{n+1}`$. Because of $`\mu m_n\le\Delta_n`$ we have $`m_n-(1-\frac\mu8)m_{n+1}\le-\Delta_n+\frac18(1+\mu)\Delta_n+1`$, and $`\delta_nK_{n+1}\ge m_{n+1}^2`$ for $`m_0`$ large. Hence

```math
𝔼\bigl[r_{n+1}\,\big|\,B_n\bigr]\le2^{-0.7\Delta_n}r_n+2^{-s(S_*(m_{n+1})+0.02m_{n+1})}.
```

Let $`\psi_n=2^{-s(S_*(m_n)+0.02m_n)}`$. As $`S_*(m_{n+1})\le S_*(m_n)+1.4\Delta_n`$, $`2^{-0.7\Delta_n}\psi_n\le2^{-0.5\Delta_n}\psi_{n+1}`$. So $`x_n:=𝔼[𝟏_{𝒢_{n-1}}r_n]`$ ($`𝒢_{-1}:=𝒱`$) satisfies $`x_{n+1}\le2^{-0.7\Delta_n}x_n+\psi_{n+1}`$, $`x_0\le\psi_0`$ by Lemma 5.6(a), and by induction $`x_n\le2\psi_n`$. By Chebyshev's inequality $`ℙ(𝒢_{n-1}\setminus𝒢_n)\le2^{s(S_*(m_n)-0.03m_n)}x_n\le2\cdot2^{-0.005m_n}`$. As $`m_n\ge(1+n\mu)m_0`$, the sum over $`n\ge1`$ is at most $`4\cdot2^{-0.005m_0}\le A^{0.004}`$; note that $`𝒢_0=𝒱`$ up to a null set. ∎

**Lemma 8.3.** *The set $`𝔅_n=\{(v,\vartheta):v\in𝒢_{n-1}\setminus𝒢_n\text{ for the angles }\vartheta\}\subset𝒱\times𝕋^N`$ is (up to a null set) a Borel set, which depends only on the coordinates $`v_j,\vartheta_j`$ with $`j\le Y_n`$.*

*Proof.* In a direction $`j`$ with $`\frac12a_j\le2^{-m_{n'}}`$ there is only one interval of generation $`n'`$. So the box $`B_n(v)`$ and all boxes $`B_{n'}(v)`$, $`n'<n`$, are determined by the $`v_j`$ with $`j\le2^{m_n/M}\le Y_n`$. The function $`F_{n'}`$ of $`(u;m)`$ is determined by $`H_0`$ and by the sets $`𝒩(B_{n''+1})`$, $`n''\le n'`$. These sets are determined by the numbers $`\kappa\cdot\Omega^{(n'')}(c)`$, where $`c`$ is the centre of $`B_{n''+1}`$, i.e. by $`I^{(n'')}(c)`$; by (4.7) this point depends on $`\vartheta_j`$, $`j\in\Lambda_{n''-1}`$, only ($`\Lambda_{-1}:=\emptyset`$). In the same way $`r_n(B_n)`$ depends on $`B_n`$ and $`\vartheta_j`$, $`j\in\Lambda_{n-1}`$, only. Now fix the boxes $`B_0\supset\dots\supset B_n`$ and one of the finitely many possible choices $`𝒩_0,\dots,𝒩_{n-1}`$ of the sets $`𝒩(B_{n'+1})`$, $`n'<n`$. Let $`𝐓_0=𝕋^N`$, and for $`n'<n`$ let $`𝐓_{n'+1}`$ be the set of the $`\vartheta\in𝐓_{n'}`$ for which $`B_{n'}`$ is good and $`𝒩(B_{n'+1})=𝒩_{n'}`$. On $`𝐓_{n'}`$ the point $`u^{(n')}(v)`$, the numbers $`\kappa\cdot\Omega^{(n')}(c)`$ and the coefficients of $`R_{n'}`$ are continuous functions of $`\vartheta`$, and $`r_{n'}`$ is a supremum of sums of such functions with values in $`[0,\infty)`$, i.e. a lower semicontinuous function. (On $`𝐓_{n'}`$ the functions $`F_{n''}`$, $`n''<n'`$, are fixed; the coefficients of $`R_{n'}`$ are Taylor and Fourier coefficients of a fixed holomorphic function at the point $`J^{(n')}(v)`$, which is a continuous function of $`\vartheta`$ by induction.) So $`𝐓_{n'+1}`$ is a Borel set, and $`𝔅_n`$ is a finite union of Borel sets. ∎

---

Next part: [`NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS-7.md`](NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS-7.md) (Sections 9 to 12).
