*Appendix of `NOTE-QUASI-INDEPENDENT-SUBSETS-OF-PROPORTIONAL-RANK.md`: proofs of Lemmas 5.1 and 5.2. Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build). The notation and the numbers of the lemmas and formulas are those of the note, and what is said at its beginning on audits applies to this text, too. No human has checked it.*

# Appendix. Proofs of Lemmas 5.1 and 5.2

The text follows Section 3 of [SR] closely. The notation is that of Section 5; $`A,W,K`$ of [SR] are here $`A',W',K'`$, and $`\log|W|`$ is replaced by the number $`D`$.

**Proof of Lemma 5.1.** Let $`\tau=s/K'\le\frac12`$. As $`\mathrm e^{\tau r}\le\cosh\tau\,(1+r\tanh\tau)`$ for $`|r|\le1`$ and $`\log\cosh\tau\le\tau^2/2`$, the left side is at most $`|A'|\tau^2/2+\log R(\tanh\tau)`$ with $`R(t)=\int_{\hat Z}\prod_{a\in A'}(1+t\,\mathrm{Re}\,\bar a)\,dy`$.

For $`S\subset A'`$ let $`\varrho(S)=\int_{\hat Z}\prod_{a\in S}(1+\mathrm{Re}\,\bar a)\,dy`$ and, for $`a\in A'\setminus S`$, $`h_a(S)=\int\mathrm{Re}\,\bar a\prod_{b\in S}(1+\mathrm{Re}\,\bar b)\,dy`$. The product $`\prod_{b\in S}(1+\mathrm{Re}\,\bar b)=\sum_{n\in\{-1,0,1\}^S}2^{-|n|}(\sum_bn_b\bar b)`$, $`|n|=\sum|n_b|`$, is a linear combination of elements of $`\langle\bar b:b\in S\rangle`$ with nonnegative coefficients. So $`\varrho(S)\ge1`$ (the term $`n=0`$), $`h_a(S)\ge0`$, and $`h_a(S)=0`$ unless $`\bar a\in\langle\bar b:b\in S\rangle`$, that is, unless $`a\in V+\langle S\rangle`$. Clearly $`h_a(S)\le\varrho(S)`$. So
```math
\varrho(S)\le\varrho(S\cup\{a\})=\varrho(S)+h_a(S)\le2\varrho(S).\qquad(A.1)
```
Let $`E_t`$ be the expectation for the random subset $`S`$ of $`A'`$ which contains each element with probability $`t`$, independently. Since $`1+t\,\mathrm{Re}\,\bar a=(1-t)+t(1+\mathrm{Re}\,\bar a)`$, we have $`R(t)=E_t\varrho(S)`$, and
```math
R'(t)=\sum_{a\in A'}\int\mathrm{Re}\,\bar a\prod_{b\ne a}(1+t\,\mathrm{Re}\,\bar b)\,dy=\sum_{a\in A'}E_th_a(S\setminus\{a\})\le\sum_{a\in A'}E_t\bigl[\varrho(S)1_{\{a\in V+\langle S\rangle\}}\bigr].
```
Let $`\tilde P_t`$ be the probability measure on the subsets of $`A'`$ with the density $`\varrho(S)/R(t)`$ with respect to the product measure. By (A.1) the conditional probability under $`\tilde P_t`$ that $`a\in S`$, given $`S\setminus\{a\}=S'`$, is
```math
\frac{t\,\varrho(S'\cup\{a\})}{t\,\varrho(S'\cup\{a\})+(1-t)\varrho(S')}\le\frac{2t}{1+t}\le2t .
```
Hence for $`t\le\frac12`$ the measure $`\tilde P_t`$ is stochastically dominated by the product measure with probability $`2t`$ (determine one after the other whether the elements of $`A'`$ belong to $`S`$). The event $`a\in V+\langle S\rangle`$ is increasing in $`S`$, therefore
```math
\frac{R'(t)}{R(t)}\le\sum_{a\in A'}\tilde P_t(a\in V+\langle S\rangle)\le E_{2t}|A'\cap(V+\langle S\rangle)|\qquad(0\le t\le\tfrac12).
```
The right side does not decrease in $`t`$. As $`\tanh\tau\le\tau`$ and $`R(0)=1`$, integration gives $`\log R(\tanh\tau)\le\tau\,E_{2\tau}|A'\cap(V+\langle S\rangle)|=\tau\,𝔼|C_{2s}|`$. $`\square`$

**Proof of Lemma 5.2.** Let $`H=16\,\rho^{-1}\log p`$. Since $`K'\ge1`$, we have $`K'\ge2s`$ and $`HK'\ge2`$ (note $`2s\le1/(4\log2)<1`$ and $`H\ge16\log2>2`$). By (a) $`W'/V`$ is a vector space over $`𝔽_p`$. We use the realisation $`S_u=\{a\in A':K'\tau_a\le u\}`$; almost surely the $`\tau_a`$ are distinct and different from $`0`$.

*Letters.* Let $`S\subset A'`$. Let $`B=B(S)`$ be the set of all $`a\in S`$ with $`a\in V+\langle S\setminus\{a\}\rangle`$, and $`L=L(S)=S\setminus B`$. The elements of $`L`$ are linearly independent modulo $`V+\langle B\rangle`$ over $`𝔽_p`$: if $`\sum_{l\in L}n_ll\in V+\langle B\rangle`$ and $`p\nmid n_{l_0}`$, then by (a) $`l_0\in V+\langle S\setminus\{l_0\}\rangle`$, and $`l_0\in B`$, a contradiction. Hence for every $`b\in V+\langle S\rangle`$ there are unique $`n_l(b)\in𝔽_p`$ $`(l\in L)`$ with $`b-\sum_{l\in L}n_l(b)\,l\in V+\langle B\rangle`$. Let $`L_b=\{l\in L:n_l(b)\ne0\}`$. For $`l\in L`$ we have $`l\in L_b`$ if and only if $`b\notin V+\langle S\setminus\{l\}\rangle`$. Let
```math
\deg(l)=|\{b\in A'\cap(V+\langle S\rangle):l\in L_b\}|=|A'\cap(V+\langle S\rangle)\setminus(V+\langle S\setminus\{l\}\rangle)|\qquad(l\in L).
```

*(i) Few elements in $`B`$.* For $`a\in A'`$ the event $`a\in V+\langle S_u\setminus\{a\}\rangle`$ is independent of the event $`a\in S_u`$. So
```math
𝔼|B(S_u)|=\sum_{a\in A'}\frac u{K'}\,ℙ(a\in V+\langle S_u\setminus\{a\}\rangle)\le\frac u{K'}\,𝔼|C_u| .\qquad(A.2)
```

*(ii) Few letters of large degree.* For $`a\in A'`$ and $`0\le u\le K'`$ let $`R_u=V+\langle S_u\setminus\{a\}\rangle`$ and $`D_a(u)=|A'\cap(R_u+\langle a\rangle)\setminus R_u|`$. If $`a\in L(S_u)`$, then $`\deg(a)=D_a(u)`$. If $`D_a(u)>0`$, then $`a\notin R_u`$. So, with $`L_H(u)=\{l\in L(S_u):\deg(l)>HK'\}`$ and the independence of $`\tau_a`$ and $`D_a(u)`$,
```math
ℙ(a\in L_H(u))=\frac u{K'}\,ℙ(D_a(u)>HK').
```
We claim that
```math
\int_0^{K'}ℙ(D_a(u)>HK')\,du\le\frac2H .\qquad(A.3)
```
For $`b\in A'\setminus\{a\}`$ let $`R_u^b=V+\langle S_u\setminus\{a,b\}\rangle`$. Say that $`b`$ *absorbs* $`a`$ if, at the time $`u=K'\tau_b`$, $`a\notin R_u^b`$ and $`a\in R_u^b+\langle b\rangle`$. Since $`R_u`$ increases with $`u`$ and the $`\tau_{a'}`$ are distinct, at most one $`b`$ absorbs $`a`$. Conditioning on $`\tau_b`$, which is independent of the sets $`S_u\setminus\{b\}`$, we get
```math
1\ge\sum_{b\ne a}ℙ(b\text{ absorbs }a)=\sum_{b\ne a}\frac1{K'}\int_0^{K'}ℙ\bigl(a\notin R_u^b,\ a\in R_u^b+\langle b\rangle\bigr)du .
```
If $`a\notin R_u`$, then an element $`b\in A'\setminus\{a\}`$ belongs to $`(R_u+\langle a\rangle)\setminus R_u`$ if and only if $`a\in R_u+\langle b\rangle`$ (this is linear algebra in the $`𝔽_p`$-space $`W'/R_u`$); such a $`b`$ is not in $`S_u`$, so $`R_u=R_u^b`$. Hence (the element $`a`$ itself is counted in $`D_a(u)`$) $`(D_a(u)-1)^+\le|\{b\ne a:a\notin R^b_u,\ a\in R^b_u+\langle b\rangle\}|`$, and $`\int_0^{K'}𝔼(D_a(u)-1)^+du\le K'`$. On the event $`D_a(u)>HK'`$ we have $`D_a(u)-1\ge\frac12HK'`$. This proves (A.3).

Summing over $`a`$ and integrating over $`u\in[s,2s]\subset[0,K']`$ we get $`\int_s^{2s}𝔼|L_H(u)|du\le\frac{2s}{K'}|A'|\frac2H`$. So we can fix $`u\in[s,2s]`$ with
```math
𝔼|L_H(u)|\le\frac{4|A'|}{HK'} .\qquad(A.4)
```
From now on $`S=S_u`$, $`B=B(S)`$, $`L=L(S)`$, $`L_H=L_H(u)`$, $`L'=L\setminus L_H`$.

*(iii) Most elements of $`C_u`$ contain a letter from $`L'`$.* Let $`Y=V+\langle B\cup L_H\rangle`$. Then $`\log|Y/V|\le(|B|+|L_H|)\log p`$, and by (b), (A.2), (A.4), $`u\log p\le2s\log p\le\frac14`$ and the choice of $`H`$
```math
𝔼|A'\cap Y|\le K'\log p\Bigl(\frac u{K'}\,𝔼|C_u|+\frac{4|A'|}{HK'}\Bigr)\le\frac14\,𝔼|C_u|+\frac\rho4|A'|\le\frac12\,𝔼|C_u| ,
```
since $`𝔼|C_u|\ge𝔼|C_s|\ge\rho|A'|`$ by (d). If $`b\in C_u\setminus Y`$, then $`L'_b:=L_b\cap L'\ne\emptyset`$. So the expected number of $`b\in C_u`$ with $`L'_b\ne\emptyset`$ is at least $`\frac12𝔼|C_u|\ge\frac\rho2|A'|`$.

*(iv) Bounded length.* We have $`\sum_{b\in C_u}|L_b'|=\sum_{l\in L'}\deg(l)\le HK'|S|`$ and $`𝔼|S|=\frac u{K'}|A'|\le\frac{2s}{K'}|A'|`$. Let $`k`$ be the smallest integer with $`k\ge\max(2,8sH/\rho)`$. By Markov's inequality the expected number of $`b\in C_u`$ with $`|L'_b|>k`$ is at most $`2sH|A'|/k\le\frac\rho4|A'|`$. So the expected number of $`b\in C_u`$ with $`1\le|L'_b|\le k`$ is at least $`\frac\rho4|A'|`$.

*(v) Random restriction.* Let $`X_0\subset L'`$ be a random subset which contains the elements of $`L'`$ independently with probability $`1/k`$. If $`1\le|L'_b|=j\le k`$, then $`|L'_b\cap X_0|=1`$ with probability $`\frac jk(1-\frac1k)^{j-1}\ge\frac1k(1-\frac1k)^{k-1}\ge\frac1{\mathrm ek}`$. For $`x\in X_0`$ let $`\deg_1(x)`$ be the number of $`b\in C_u`$ with $`L_b'\cap X_0=\{x\}`$; then $`\deg_1(x)\le\deg(x)\le HK'`$. With $`\rho_1=\rho/(8\mathrm ek)`$ we get $`𝔼\sum_{x\in X_0}\deg_1(x)\ge2\rho_1|A'|`$. Let $`c_1=\rho_1/(2s)`$. As $`𝔼\,c_1K'|S|\le c_1\cdot2s|A'|=\rho_1|A'|`$, there is a realisation of $`S`$ and $`X_0`$ with
```math
\sum_{x\in X_0}\deg_1(x)-c_1K'|S|\ge\rho_1|A'| .
```
We fix it. Let $`X_1=\{x\in X_0:\deg_1(x)\ge c_1K'\}`$. The elements of $`X_0\setminus X_1`$ contribute at most $`c_1K'|S|`$ to the sum, so $`HK'|X_1|\ge\rho_1|A'|>0`$, and by (c)
```math
m:=|X_1|\ge1,\qquad m\ge\frac{\rho_1|A'|}{HK'}\ge\frac{\rho_1\eta}H\,D .
```
Let $`V'=V+\langle B\rangle+\langle L\setminus X_0\rangle`$. Since $`L`$ is linearly independent modulo $`V+\langle B\rangle`$, the set $`X_0`$ is linearly independent modulo $`V'`$. For $`x\in X_1`$ each $`b`$ counted by $`\deg_1(x)`$ lies in $`n_x(b)x+V'`$ (the other letters of $`L_b`$ are not in $`X_0`$, since $`L_b\cap X_0=L'_b\cap X_0=\{x\}`$). So for some $`n\in\{1,\dots,p-1\}`$ the coset $`nx+V'`$ contains at least $`c_1K'/(p-1)`$ elements of $`A'`$; put $`x'=nx`$. The elements $`x'`$, $`x\in X_1`$, are linearly independent modulo $`V'`$, and the lemma holds with $`c=\min\bigl(\frac12,\ \rho_1\eta/H,\ c_1/(p-1)\bigr)`$. $`\square`$
