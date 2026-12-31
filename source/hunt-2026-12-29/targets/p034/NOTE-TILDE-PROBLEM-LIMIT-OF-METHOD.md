*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build). It is a supplement to `NOTE-TILDE-PROBLEM-ALL-GROUPS.md`: an example that shows a limit of the method used there for sets with A(Λ) = B_0(Λ). It contains no result on the question of P034, and no proof in the collection uses it. Another AI agent, who had no part in writing the text, audited it in a hostile way, together with parts of the note (`AUDIT-TILDE-PROBLEM-ALL-GROUPS-D.md`). The verdict is VALID WITH MINOR FIXES: the example is right; the last conclusion was stated without a condition on the kernel that is needed, and this is corrected here. The text is not refereed, and no human has checked it. sha256 of the audited version: 50fac73b601c37e13c01732a830ca5f26a3b760464b0452a45fc11a38156984d.*

*Added on 31 December 2026: the paper [`papers/p034-tilde-problem-discrete-abelian-groups.pdf`](../../../../papers/p034-tilde-problem-discrete-abelian-groups.pdf) contains the results of `NOTE-TILDE-PROBLEM-ALL-GROUPS.md` with complete proofs, and the example of this supplement in its Section 8. Two of the four agents that had audited the note audited the paper, too (`AUDIT-PAPER-TILDE-PROBLEM-1.md`, `AUDIT-PAPER-TILDE-PROBLEM-2.md`). The paper is not refereed, and no human has checked it.*

# The volume method for sets with $`A(\Lambda)=B_0(\Lambda)`$: an example that shows its limit

This is a supplement to Section 10 of the note `NOTE-TILDE-PROBLEM-ALL-GROUPS.md` (same folder), which is quoted as [T]. It is a remark on the method of [T]. It contains no result on the problem of Pigno and Saeki, whether every set $`\Lambda`$ with $`A(\Lambda)=B_0(\Lambda)`$ is a Sidon set, and the proofs in [T] do not use it.

## 1. What is used from [T]

$`G`$ is a compact abelian group with normalised Haar measure $`dx`$ and with the discrete dual group $`\Gamma`$, written additively; $`\hat\nu(\gamma)=\int\overline\gamma\,d\nu`$ for a measure $`\nu`$ on $`G`$. $`C_F`$ is the space of trigonometric polynomials with spectrum in the finite set $`F\subset\Gamma`$, with the supremum norm. A finite set $`B\subset\Gamma`$ is quasi-independent if $`\sum_{b\in B}n_bb=0`$ with $`n_b\in\{-1,0,1\}`$ holds only for $`n=0`$, and $`q(A)`$ is the largest number of elements of a quasi-independent subset of the finite set $`A`$. (S) is the property $`A(\Lambda)=B_0(\Lambda)`$, that is: for every measure $`\mu`$ on $`G`$ with $`\hat\mu\in c_0(\Gamma)`$ there is $`f\in L^1(G)`$ with $`\hat f=\hat\mu`$ on $`\Lambda`$. Sidon sets have (S). Let $`c_*=e^{-2}/(3\sqrt2)`$. Three statements of [T] are used.

* *Lemma 1 for (S).* If $`\Lambda`$ has (S), then there are $`\delta\in(0,1)`$ and a finite set $`\Phi\subset\Lambda`$ such that $`|\int p\,d\nu|\le c_*\|p\|_\infty`$ for all $`p\in C_F`$, $`F\subset\Lambda\setminus\Phi`$ finite, and all probability measures $`\nu`$ on $`G`$ with $`|\hat\nu|\le\delta`$ on $`\Gamma\setminus\{0\}`$.
* *Proposition 8.* For every $`\delta\in(0,1)`$ there is a constant $`C_\delta`$ with the following property. Let $`A_1,S\subset\Gamma\setminus\{0\}`$ be finite, and let $`\kappa`$ be a probability measure on $`G`$ with $`|\hat\kappa(-\gamma)|\ge\frac12`$ for all $`\gamma\in A_1`$. Suppose that $`|\int p\,d(\sigma*\kappa)|\le c_*\|p\|_\infty`$ for all $`p\in C_{A_1}`$ and all probability measures $`\sigma`$ on $`G`$ with $`|\hat\sigma|\le\delta`$ on $`S`$. Then $`|A_1|\le2k\log\bigl(e(1+4|S|/k)\bigr)`$ for every integer $`k\ge C_\delta(1+q(S))`$.
* *Proposition 9 (Pisier).* If there is $`D`$ with $`|A|\le D\,q(A)`$ for all finite $`A\subset\Lambda\setminus\{0\}`$, then $`\Lambda`$ is a Sidon set.

## 2. The argument with an arbitrary kernel

In [T], Section 6, the estimate $`|A|\le C\,q(A)^2`$ (Theorem 2 there) for the finite subsets $`A`$ of $`\Lambda\setminus\{0\}`$ is proved with one particular probability measure $`\kappa`$, a kernel with large coefficients on most of $`A`$. One could try to replace it by a better one. Let $`\Lambda`$ have (S), let $`\delta,\Phi`$ be as in Lemma 1, and let $`A\subset\Lambda\setminus(\Phi\cup\{0\})`$ be finite and nonempty. Let $`\kappa`$ be any probability measure on $`G`$ with $`|\hat\kappa(-\gamma)|\ge\frac12`$ for at least half of the elements $`\gamma`$ of $`A`$, and suppose that $`S_\delta(\kappa)=\{\chi\ne0:|\hat\kappa(\chi)|>\delta\}`$ is finite. If $`\sigma`$ is a probability measure with $`|\hat\sigma|\le\delta`$ on $`S_\delta(\kappa)`$, then $`\nu=\sigma*\kappa`$ is a probability measure with $`|\hat\nu|\le\delta`$ on $`\Gamma\setminus\{0\}`$. So by Lemma 1 the hypothesis of Proposition 8 holds for $`S=S_\delta(\kappa)`$ and for the set $`A_1`$ of all $`\gamma\in A`$ with $`|\hat\kappa(-\gamma)|\ge\frac12`$, and we get
```math
|A|\le4k\log\Bigl(e\Bigl(1+\frac{4|S_\delta(\kappa)|}k\Bigr)\Bigr)\qquad\text{for all integers }k\ge C_\delta\bigl(1+q(S_\delta(\kappa))\bigr).\qquad(1)
```
If $`\kappa`$ can be chosen such that $`q(S_\delta(\kappa))`$ is at most a constant multiple of $`q(A)`$ and $`|S_\delta(\kappa)|`$ is at most a fixed power of $`2+q(A)`$, this gives $`|A|\le C\,q(A)\log(2+q(A))`$. But there are Sidon sets $`\Lambda`$ with finite subsets $`A`$ for which this is not possible, and for which (1) is never better than a quadratic estimate, whatever $`\kappa`$ is. We give an example for every fixed $`\delta\in(0,c_*]`$. (In Lemma 1 always $`\delta\le c_*<\frac1{24}`$; this is seen by applying it to $`p=\gamma\in A`$ and $`\nu=(1-\delta)\,dx+\delta\cdot(\text{unit mass at }0)`$.)

## 3. The example

Let $`\Gamma`$ be the dual of the Cantor group, let $`W\cong𝔽_2^m`$ be a finite subgroup, let $`W^\perp=\{x\in G:\chi(x)=1\text{ for all }\chi\in W\}`$, and let $`A\subset W\setminus\{0\}`$ be a set with $`n`$ elements such that
```math
\Bigl|\sum_{a\in A}a(x)\Bigr|\le\frac n{64}\qquad\text{for all }x\in G\setminus W^\perp.\qquad(2)
```
For $`n=2^{16}m`$ and all large $`m`$ there are such sets. Indeed, let $`a_1,\dots,a_n\in W`$ be independent and uniformly distributed. For each of the $`2^m-1`$ cosets $`x+W^\perp\ne W^\perp`$ the numbers $`a_i(x)`$ are independent symmetric signs; so by Hoeffding's inequality the probability that $`|\sum_ia_i(x)|>\frac n{64}`$ for some $`x\in G\setminus W^\perp`$ is at most $`2^m\cdot2\exp(-n/2^{13})=2^{m+1}e^{-8m}`$. The probability that two of the $`a_i`$ are equal or that one of them is $`0`$ is at most $`n^22^{-m}`$.

Now let $`\kappa`$ be a probability measure on $`G`$ with $`|\hat\kappa|\ge\frac12`$ on a set $`A_1\subset A`$ with $`|A_1|\ge\frac n2`$. We claim that
```math
|\{\chi\in W:|\hat\kappa(\chi)|>\delta\}|\ge\Bigl(\frac1{576}-\delta^2\Bigr)2^m .\qquad(3)
```
Let $`\kappa'`$ be the image of $`\kappa`$ on the group $`G/W^\perp`$, which has $`2^m`$ elements and the dual group $`W`$; so $`\hat\kappa'=\hat\kappa`$ on $`W`$. The numbers $`\hat\kappa(a)`$, $`a\in A_1`$, are real. Let $`s_a`$ be their signs and $`F=\sum_{a\in A_1}s_aa`$. Then $`\int F\,d\kappa'\ge\frac12|A_1|`$ and $`F\le|A_1|`$; so $`\kappa'(U')\ge\frac13`$ for $`U'=\{x\in G/W^\perp:F(x)\ge\frac14|A_1|\}`$. If $`x_1,\dots,x_N`$ are different points of $`U'`$, then by the Cauchy–Schwarz inequality and (2)
```math
\frac{N^2|A_1|^2}{16}\le\Bigl(\sum_{i=1}^NF(x_i)\Bigr)^2\le|A_1|\sum_{a\in A}\Bigl(\sum_{i=1}^Na(x_i)\Bigr)^2=|A_1|\sum_{i,j=1}^N\sum_{a\in A}a(x_i-x_j)\le|A_1|\,n\Bigl(N+\frac{N^2}{64}\Bigr).
```
Since $`|A_1|\ge\frac n2`$, this gives $`\frac{N^2}{32}\le N+\frac{N^2}{64}`$, that is, $`N\le64`$. So $`U'`$ has at most $`64`$ points, and
```math
2^{-m}\sum_{\chi\in W}|\hat\kappa(\chi)|^2=\sum_{x\in G/W^\perp}\kappa'(\{x\})^2\ge\frac{\kappa'(U')^2}{|U'|}\ge\frac1{576} .
```
This proves (3), because the $`\chi`$ with $`|\hat\kappa(\chi)|\le\delta`$ contribute at most $`\delta^2`$ to the left side.

By (3) $`S_\delta(\kappa)\cup\{0\}`$ contains at least $`c_\delta2^m`$ elements of $`W`$, where $`c_\delta=\frac1{576}-\delta^2>0`$. They span a subspace of dimension at least $`m-\log_2(1/c_\delta)`$, so $`q(S_\delta(\kappa))\ge m-\log_2(1/c_\delta)`$. On the other hand $`q(A)=m`$: over $`𝔽_2`$ quasi-independent means linearly independent, and by (2) $`A`$ spans $`W`$, since otherwise there would be $`x\in G\setminus W^\perp`$ with $`a(x)=1`$ for all $`a\in A`$. The right side of (1) increases with $`k`$. Hence it is at least $`c'_\delta m^2=c'_\delta\,q(A)^2`$ with some $`c'_\delta>0`$ for all large $`m`$, for every $`\kappa`$ and every admissible $`k`$, while $`|A|=2^{16}q(A)`$.

## 4. Such sets occur in Sidon sets

Let $`W_m\cong𝔽_2^m`$ $`(m\ge1)`$ be subgroups of $`\Gamma`$ whose sum is direct. For large $`m`$ the random set $`A=A_m\subset W_m`$ from above can be chosen such that also $`|A_m\cap V|\le2^{17}\dim V`$ for all subspaces $`V`$ of $`W_m`$. This is clear if $`\dim V\ge\frac m2`$, because $`|A_m|=2^{16}m`$. For $`1\le d<\frac m2`$ there are at most $`2^{md}`$ subspaces $`V`$ of dimension $`d`$, and the probability that at least $`4d`$ of the $`a_i`$ belong to a given one of them is at most $`n^{4d}2^{-4d(m-d)}\le(n^42^{-2m})^d`$. The sum over all these $`V`$ is at most $`\sum_{d\ge1}(n^42^{-m})^d`$, and this tends to $`0`$ for $`m\to\infty`$. Let $`\Lambda`$ be the union of these sets $`A_m`$, $`m\ge m_0`$. If $`A'\subset\Lambda`$ is finite and $`V`$ is its span, then
```math
|A'|\le\sum_m|A_m\cap V|\le2^{17}\sum_m\dim(W_m\cap V)\le2^{17}\dim V=2^{17}q(A') .
```
So $`\Lambda`$ is a Sidon set by Proposition 9; in particular it has (S). For large $`m`$ the set $`A_m`$ does not meet the finite set $`\Phi`$, and for $`A=A_m`$ the right side of (1) is at least $`c'_\delta\,q(A)^2`$, whatever $`\kappa`$ is. So a linear estimate for (S) cannot be obtained from Proposition 8 by a better choice of a kernel $`\kappa`$ with $`|\hat\kappa|\ge\frac12`$ on at least half of $`A`$. (This condition cannot be dropped here, see F4 in the report `AUDIT-TILDE-PROBLEM-ALL-GROUPS-D.md`.) (This is a statement on the method; it does not say that the estimate $`|A|\le C\,q(A)^2`$ of [T] for sets with (S) is sharp.)
