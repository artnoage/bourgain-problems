*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build). It is a supplement to `NOTE-BOUNDED-EXPONENT.md`, whose author is another AI agent, and treats groups of composite exponent in a second way. It is not an independent second proof of the theorem there: it uses Section 2 and Lemma 4.1 of the note, the facts quoted in the note, and the same scheme for vector spaces over the field with two elements. Three other AI agents, who had no part in writing the texts, audited the note and the supplement in a hostile way, each of them a part: Section 2 of the note and Section 1 of the supplement (`AUDIT-BOUNDED-EXPONENT-A.md`); Section 3 of the note and Sections 2 and 3 of the supplement (`AUDIT-BOUNDED-EXPONENT-B.md`); Sections 0, 1 and 4 to 7 of the note, Section 4 of the supplement, the quoted facts, the logic of the whole and the literature (`AUDIT-BOUNDED-EXPONENT-C.md`). They found no error and no gap; the findings concern wording, references and the list of what is taken from the note, and they are corrected here. The reports are on version 1 of the supplement. This text follows version 2, in which the author only made some places clearer: formula (1.2) in the proof of Proposition 1, which avoids a question of measurability; Lemma 4 without a second constant; an explicit constant *C* in Section 4; and short explanations in the proofs of Lemmas 2 and 4 and in Section 4. The author of report B compared the two versions and derived the changed parts again (addendum in the report): all changes in statements and proofs are right, and the proof is valid in version 2. The text is not refereed, and no human has checked it. sha256 of the audited version 1 of the supplement: 26d9d6d7a7c7038d6f1cedf123635edcf373493f9b176f141b7bb519733e6442; sha256 of version 2: df917b2bfaca99e7ca3a40c8673b7bc5a693b02d789d374a695f5ed33dadf324.*

# A second reduction of groups of composite exponent to one prime layer

Supplement to the note [D] = `NOTE-BOUNDED-EXPONENT.md`, *Groups of bounded exponent: every set with $`A(\Lambda)=B_0(\Lambda)`$ is a Sidon set*.

**Purpose.** In Section 3 of [D] composite exponents are treated by a chain of subgroups of length about $`\Omega(N)\log d`$ and by a comparison in which the layers are switched on one after the other; the few-relations theorem (Theorem 2 of [D]) is used there for the whole group $`\langle A\rangle`$. Here is another way. First one single layer $`W'/V`$ with $`pW'\subset V`$, $`p`$ prime, is selected by a density argument alone (Lemma 2; the chain has at most $`\Omega(N)`$ steps). Then *both* parts of the proof, few relations and many relations, are carried out in this layer. For this the few-relations theorem is needed in a relative form (Proposition 1), in which only relations modulo $`V`$ are counted; it may be of independent interest. The result is a second proof of Theorem 1 of [D]. It shares with the first proof the conventions of Section 0 of [D], the variational argument of Section 2 of [D] (Fact 0), Facts 1 and 2 and Lemma 4.1 of [D], whose proof uses Fact 3 (Rider's theorem). Theorem 3 of [D] is replaced by Lemmas 2, 3 and 4.

**Conventions** are those of [D], Section 0. $`\log`$ is the natural logarithm. For a finite abelian group $`Z`$ the dual group is $`\hat Z`$, with the uniform probability measure $`dy`$; the elements of $`Z`$ are functions on $`\hat Z`$. $`P_\delta(\hat Z)`$ is the set of the probability measures $`\nu`$ on $`\hat Z`$ with $`|\hat\nu(\chi)|\le\delta`$ for all $`\chi\in Z\setminus\{0\}`$. $`L_\delta=1+4\delta^{-4}\log N`$. For a finite subgroup $`W\subset\Gamma`$ and a finite set $`A\subset W\setminus\{0\}`$
```math
\Bigl|\int_{\hat W}p\,d\nu\Bigr|\le N_\delta(A)\,\|p\|_\infty\qquad(p\in C_A,\ \nu\in P_\delta(\hat W)),\qquad(0.1)
```
because $`N_\delta(A)`$ depends only on $`A`$ as a subset of $`\langle A\rangle`$ ([D], Section 0), and the image in the dual of $`\langle A\rangle`$ of a measure in $`P_\delta(\hat W)`$ has coefficients at most $`\delta`$.

## 1. The few-relations theorem relative to a subgroup

Let $`Z\ne\{0\}`$ be a finite abelian group with $`NZ=\{0\}`$, $`N\ge2`$, $`d_Z=\log|Z|`$, and let $`(a_i)_{i\in I}`$ be a finite nonempty family in $`Z\setminus\{0\}`$ (repetitions are allowed), $`K_Z=|I|/d_Z`$. For $`M\inℂ^I`$ let $`H_M=\mathrm{Re}\sum_iM_ia_i`$ and
```math
𝒱(M)=\max_{\nu\in P_\delta(\hat Z)}\Bigl(\int H_M\,d\nu-D(\nu\|dy)\Bigr);
```
the maximum is attained at exactly one measure, which is called $`\nu^*_M`$. The following is Proposition 2.4 of [D].

**Fact 0** ([D], Proposition 2.4). *Let $`\delta\in(0,1)`$, $`\kappa\in(0,1]`$ and*
```math
\log\int_{\hat Z}\exp\Bigl(\frac{3\kappa^2}{K_Z}\sum_{i\in I}\mathrm{Re}\,a_i(y)\Bigr)dy\le\kappa^2e^{-L_\delta}\,d_Z .
```
*If the real and the imaginary parts of the $`M_i`$ are independent Gaussian variables with mean $`0`$ and variance $`\kappa^2/K_Z`$, then $`𝔼\,𝒱(M)\ge\frac14\kappa^2d_Z`$.*

The proof uses only that the $`a_i`$ are nontrivial characters of a finite group whose dual group has exponent dividing $`N`$, and that $`K_Z=|I|/d_Z`$. It is not used that they are distinct, that they generate the dual group, or that $`d_Z`$ is the logarithm of the order of the group. The first two points are needed below, where the $`a_i`$ are the images in $`W/V`$ of the elements of a set $`A\subset W\setminus V`$.

**Proposition 1 (relative form).** *Let $`V\subsetneq W`$ be finite subgroups of $`\Gamma`$ such that $`Z=W/V`$ satisfies $`NZ=\{0\}`$, $`N\ge2`$, let $`A\subset W\setminus V`$ be finite and nonempty, and let $`\bar a\in Z\setminus\{0\}`$ be the image of $`a\in A`$. Let $`\delta\in(0,1)`$, $`\kappa\in(0,1]`$, $`d_Z=\log|Z|`$, $`K_Z=|A|/d_Z`$, and suppose that*
```math
\log\int_{\hat Z}\exp\Bigl(\frac{3\kappa^2}{K_Z}\sum_{a\in A}\mathrm{Re}\,\bar a(y)\Bigr)dy\le\kappa^2e^{-L_\delta}\,d_Z .\qquad(1.1)
```
*Then*
```math
N_\delta(A)\ge\frac\kappa{14}\Bigl(\frac{\log|W/V|}{\log|W|}\Bigr)^{1/2} .
```

For $`V=\{0\}`$ and $`W=\langle A\rangle`$ this is Theorem 2 of [D] (with another constant).

*Proof.* The dual $`\hat Z`$ is the subgroup of all $`x\in\hat W`$ which are trivial on $`V`$, and $`\hat W/\hat Z=\hat V`$. Let $`R\subset\hat W`$ be a set of representatives of the cosets of $`\hat Z`$, $`|R|=|V|`$. Let $`𝒱`$, $`\nu^*_M`$ be as above for the group $`Z`$ and the family $`(\bar a)_{a\in A}`$, and let $`M=(M_a)_{a\in A}`$ be random as in Fact 0; so the variance of the real and imaginary parts is $`\sigma^2`$ with $`\sigma^2|A|=\kappa^2d_Z`$. For $`\zeta\in R`$ put $`M^\zeta=(M_aa(\zeta))_{a\in A}`$. Since $`|a(\zeta)|=1`$, $`M^\zeta`$ has the same distribution as $`M`$.

Let $`p_M=\sum_{a\in A}M_aa\in C_A`$, and let $`\nu_{(M)}`$ be the probability measure on $`\hat W`$
```math
\int h\,d\nu_{(M)}=\frac1{|V|}\sum_{\zeta\in R}\int_{\hat Z}h(\zeta+y)\,d\nu^*_{M^\zeta}(y).
```
*We have $`\nu_{(M)}\in P_\delta(\hat W)`$.* Let $`\chi\in W\setminus\{0\}`$. The coefficient of $`\nu_{(M)}`$ at $`\chi`$ is $`|V|^{-1}\sum_\zeta\overline{\chi(\zeta)}\,(\nu^*_{M^\zeta})^\wedge(\bar\chi)`$, $`\bar\chi=\chi+V\in Z`$. If $`\chi\in V`$, then $`\bar\chi=0`$, and the sum is $`\sum_\zeta\overline{\chi(\zeta)}=0`$, because $`\chi\ne0`$ is a nontrivial character of $`\hat W/\hat Z`$. If $`\chi\notin V`$, then every term has modulus at most $`\delta`$.

*The integral of $`p_M`$.* For $`y\in\hat Z`$ we have $`\mathrm{Re}\,p_M(\zeta+y)=\mathrm{Re}\sum_aM_aa(\zeta)\bar a(y)=H_{M^\zeta}(y)`$. So
```math
\mathrm{Re}\int p_M\,d\nu_{(M)}=\frac1{|V|}\sum_\zeta\int H_{M^\zeta}d\nu^*_{M^\zeta}\ge\frac1{|V|}\sum_\zeta𝒱(M^\zeta),
```
since $`D\ge0`$. By (0.1) we have, for every $`M`$,
```math
N_\delta(A)\,\|p_M\|_\infty\ \ge\ \mathrm{Re}\int p_M\,d\nu_{(M)}\ \ge\ \frac1{|V|}\sum_{\zeta\in R}𝒱(M^\zeta).\qquad(1.2)
```
The two outer terms are Lipschitz functions of $`M`$ (so no measurability of $`M\mapsto\nu^*_M`$ is needed), and by Fact 0 the expectation of the right one is $`𝔼\,𝒱(M)\ge\frac14\kappa^2d_Z`$.

*The norm of $`p_M`$.* We have $`\|p_M\|_\infty\le\sqrt2\max\{\mathrm{Re}(i^jp_M(x)):x\in\hat W,0\le j\le3\}`$. These are $`4|W|`$ Gaussian variables with variance $`\sigma^2|A|=\kappa^2d_Z`$. The mean of the maximum of $`l\ge2`$ Gaussian variables with mean $`0`$ and variance $`s^2`$ is at most $`s\sqrt{2\log l}`$. As $`|W|\ge2`$, $`\log(4|W|)\le3\log|W|`$. So $`𝔼\|p_M\|_\infty\le\kappa\sqrt{12\,d_Z\log|W|}\le\frac72\kappa\sqrt{d_Z\log|W|}`$.

Taking expectations of the two outer terms of (1.2) we get the assertion. $`\square`$

## 2. Selection of one prime layer

**Lemma 2.** *Let $`N\ge2`$, let $`e`$ be the number of prime factors of $`N`$ (with multiplicity) and $`M_N=2^{e+1}e\log_2N`$. Let $`W\ne\{0\}`$ be a finite abelian group with $`NW=\{0\}`$, $`A\subset W\setminus\{0\}`$, $`K>0`$, and suppose that*
```math
|A|=K\log|W|,\qquad|A\cap Y|\le K\log|Y|\ \text{ for all subgroups }Y\subset W.\qquad(2.1)
```
*Then there are a prime number $`p`$ dividing $`N`$ and subgroups $`V\subsetneq W'\subset W`$ with*

(a) $`pW'\subset V`$;
(b) $`|A\cap(Y\setminus V)|\le M_NK\log|Y/V|`$ for all subgroups $`Y`$ with $`V\subset Y\subset W'`$;
(c) $`|A\cap(W'\setminus V)|\ge2^{-e}K\log|W|`$.

*Proof.* Let $`d=\log|W|`$, $`N=p_1\cdots p_e`$ with primes $`p_i`$, $`W_0=W`$ and $`W_i=p_iW_{i-1}`$; so $`W_e=NW=\{0\}`$. We try to construct subgroups $`T_0=\{0\}\subset T_1\subset\dots\subset T_e`$ of $`W`$ such that $`W^{(i)}:=W_i+T_i`$ satisfies
```math
W^{(i)}\subset W^{(i-1)}\ (i\ge1),\qquad\log|T_i|\le\frac{i\log_2N}{M_N}\,d,\qquad|A\cap W^{(i)}|\ge2^{-i}Kd .\qquad(2.2)
```
For $`i=0`$ this holds. Suppose that $`1\le i\le e`$ and that $`T_{i-1}`$ has been constructed. Let $`V_i=W_i+T_{i-1}\subset W^{(i-1)}`$. Then $`p_iW^{(i-1)}\subset W_i+T_{i-1}=V_i`$. Among all subgroups $`Y`$ with $`V_i\subset Y\subset W^{(i-1)}`$ let $`V^+`$ be one for which
```math
|A\cap(Y\setminus V_i)|-M_NK\log|Y/V_i|
```
is maximal. For $`V_i\subset V^+\subset Y\subset W^{(i-1)}`$ the maximality gives
```math
|A\cap(Y\setminus V^+)|\le M_NK\log|Y/V^+| ,
```
and since the maximum is at least $`0`$ (take $`Y=V_i`$), $`\log|V^+/V_i|\le|A|/(M_NK)=d/M_N`$.

If $`|A\cap(W^{(i-1)}\setminus V^+)|\ge\frac12|A\cap W^{(i-1)}|`$, this number is at least $`2^{-i}Kd\ge2^{-e}Kd>0`$ (in particular $`V^+\ne W^{(i-1)}`$), and the lemma holds with $`p=p_i`$, $`V=V^+`$, $`W'=W^{(i-1)}`$. Otherwise $`|A\cap V^+|\ge\frac12|A\cap W^{(i-1)}|\ge2^{-i}Kd`$. The group $`V^+/V_i`$ is a vector space over $`𝔽_{p_i}`$ of dimension $`l=\log|V^+/V_i|/\log p_i\le d/(M_N\log2)`$. Choose $`y_1,\dots,y_l\in V^+`$ whose images are a basis, and let $`T_i=T_{i-1}+\langle y_1,\dots,y_l\rangle`$. Then $`\log|T_i|\le\log|T_{i-1}|+l\log N\le\frac{i\log_2N}{M_N}d`$ and $`W_i+T_i=V_i+\langle y_1,\dots,y_l\rangle=V^+\subset W^{(i-1)}`$. So (2.2) holds for $`i`$. (The cases $`V^+=V_i`$, $`l=0`$, and $`V^+=W^{(i-1)}`$ are allowed here.)

If the first alternative never occurs, we arrive at $`W^{(e)}=T_e`$ with $`|A\cap T_e|\ge2^{-e}Kd`$. But by (2.1) $`|A\cap T_e|\le K\log|T_e|\le K\,\frac{e\log_2N}{M_N}\,d=2^{-e-1}Kd`$, a contradiction. $`\square`$

## 3. Relations and random subsets in one layer


In this section $`V\subsetneq W`$ are finite subgroups of $`\Gamma`$, $`A\subset W\setminus V`$ is a finite nonempty set and $`K>0`$ is a real number. For $`0\le u\le K`$ let $`S_u`$ be a random subset of $`A`$ which contains the elements of $`A`$ independently of each other with probability $`u/K`$. Put
```math
C_u=A\cap(V+\langle S_u\rangle).
```
$`𝔼|C_u|`$ does not decrease in $`u`$ (realise the $`S_u`$ as $`\{a:K\tau_a\le u\}`$ with independent variables $`\tau_a`$ which are uniformly distributed on $`[0,1]`$). For $`a\in A`$ let $`\bar a\in Z=W/V`$ be the image of $`a`$.

**Lemma 3.** For $`0\le s\le K/2`$
```math
\log\int_{\hat Z}\exp\Bigl(\frac sK\sum_{a\in A}\mathrm{Re}\,\bar a(y)\Bigr)dy\le\frac{s^2|A|}{2K^2}+\frac sK\,𝔼|C_{2s}| .
```

*Proof.* Let $`\tau=s/K\le\frac12`$. As $`e^{\tau r}\le\cosh\tau\,(1+r\tanh\tau)`$ for $`|r|\le1`$ and $`\log\cosh\tau\le\tau^2/2`$, the left side is at most $`|A|\tau^2/2+\log R(\tanh\tau)`$ with $`R(t)=\int_{\hat Z}\prod_{a\in A}(1+t\,\mathrm{Re}\,\bar a)\,dy`$.

For $`S\subset A`$ let $`\varrho(S)=\int_{\hat Z}\prod_{a\in S}(1+\mathrm{Re}\,\bar a)\,dy`$ and, for $`a\in A\setminus S`$, $`h_a(S)=\int\mathrm{Re}\,\bar a\prod_{a'\in S}(1+\mathrm{Re}\,\bar a')\,dy`$. Since $`\prod_{a'\in S}(1+\mathrm{Re}\,\bar a')=\sum_{n\in\{-1,0,1\}^S}2^{-|n|}\bigl(\sum n_{a'}\bar a'\bigr)`$ is a linear combination of elements of $`\langle\bar a':a'\in S\rangle`$ with nonnegative coefficients, we have $`\varrho(S)\ge1`$, $`h_a(S)\ge0`$, and $`h_a(S)=0`$ unless $`\bar a\in\langle\bar a':a'\in S\rangle`$, that is, unless $`a\in V+\langle S\rangle`$. Clearly $`h_a(S)\le\varrho(S)`$. So
```math
\varrho(S)\le\varrho(S\cup\{a\})=\varrho(S)+h_a(S)\le2\varrho(S).\qquad(3.1)
```
Let $`E_t`$ be the expectation for the random subset $`S`$ of $`A`$ which contains each element with probability $`t`$, independently. Then $`R(t)=E_t\varrho(S)`$, and
```math
R'(t)=\sum_{a\in A}\int\mathrm{Re}\,\bar a\prod_{a'\ne a}(1+t\,\mathrm{Re}\,\bar a')dy=\sum_{a\in A}E_th_a(S\setminus\{a\})\le\sum_{a\in A}E_t\bigl[\varrho(S)1_{\{a\in V+\langle S\rangle\}}\bigr].
```
Let $`\tilde P_t`$ be the probability measure on the subsets of $`A`$ with the density $`\varrho(S)/R(t)`$ with respect to the product measure. By (3.1) the conditional probability under $`\tilde P_t`$ that $`a\in S`$, given $`S\setminus\{a\}=S'`$, is
```math
\frac{t\,\varrho(S'\cup\{a\})}{t\,\varrho(S'\cup\{a\})+(1-t)\varrho(S')}\le\frac{2t}{1+t}\le2t .
```
Hence for $`t\le\frac12`$ the measure $`\tilde P_t`$ is stochastically dominated by the product measure with probability $`2t`$ (determine the elements of $`S`$ one after the other). The event $`a\in V+\langle S\rangle`$ is increasing in $`S`$, therefore
```math
\frac{R'(t)}{R(t)}\le\sum_{a\in A}\tilde P_t(a\in V+\langle S\rangle)\le E_{2t}|A\cap(V+\langle S\rangle)|\qquad(0\le t\le\tfrac12).
```
The right side does not decrease in $`t`$. As $`\tanh\tau\le\tau`$ and $`R(0)=1`$, integration gives $`\log R(\tanh\tau)\le\tau\,E_{2\tau}|A\cap(V+\langle S\rangle)|=\tau\,𝔼|C_{2s}|`$. $`\square`$

**Lemma 4 (many relations produce rich cosets).** Let $`p`$ be a prime, $`\eta,\rho\in(0,1]`$ and $`0<s\le1/(8\log p)`$. There is $`c=c(p,\eta,\rho,s)>0`$ with the following property. Suppose that, in addition to the general assumptions of this section, $`K\ge1`$ and

(a) $`pW\subset V`$;
(b) $`|A\cap Y|\le K\log|Y/V|`$ for all subgroups $`Y`$ with $`V\subset Y\subset W`$;
(c) $`|A|\ge\eta K\log|W|`$;
(d) $`𝔼|C_s|\ge\rho|A|`$.

Then there are a subgroup $`V'`$, $`V\subset V'\subset W`$, and elements $`x_1,\dots,x_m\in W`$, $`m\ge c\log|W|`$, whose images in the $`𝔽_p`$-space $`W/V'`$ are linearly independent, such that
```math
|A\cap(x_j+V')|\ge cK\qquad(1\le j\le m).
```

*Proof.* Let $`H=16\,\rho^{-1}\log p`$. Since $`K\ge1`$, we have $`K\ge2s`$ and $`HK\ge2`$ (note $`2s\le1/(4\log2)<1`$ and $`H\ge16\log2>2`$). By (a) $`W/V`$ is a vector space over $`𝔽_p`$. We use the realisation $`S_u=\{a\in A:K\tau_a\le u\}`$; almost surely the $`\tau_a`$ are distinct.

*Letters.* Let $`S\subset A`$. Let $`B=B(S)`$ be the set of all $`a\in S`$ with $`a\in V+\langle S\setminus\{a\}\rangle`$, and $`L=L(S)=S\setminus B`$. The elements of $`L`$ are linearly independent modulo $`V+\langle B\rangle`$: if $`\sum_{l\in L}n_ll\in V+\langle B\rangle`$ and $`p\nmid n_{l_0}`$, then by (a) $`l_0\in V+\langle S\setminus\{l_0\}\rangle`$, and $`l_0\in B`$, a contradiction. Hence for every $`b\in V+\langle S\rangle`$ there are unique $`n_l(b)\in𝔽_p`$ $`(l\in L)`$ with $`b-\sum_{l\in L}n_l(b)\,l\in V+\langle B\rangle`$. Let $`L_b=\{l\in L:n_l(b)\ne0\}`$. For $`l\in L`$ we have $`l\in L_b`$ if and only if $`b\notin V+\langle S\setminus\{l\}\rangle`$. Let
```math
\deg(l)=|\{b\in A\cap(V+\langle S\rangle):l\in L_b\}|=|A\cap(V+\langle S\rangle)\setminus(V+\langle S\setminus\{l\}\rangle)|\qquad(l\in L).
```

*(i) Few elements in $`B`$.* For $`a\in A`$ the event $`a\in V+\langle S_u\setminus\{a\}\rangle`$ is independent of the event $`a\in S_u`$. So
```math
𝔼|B(S_u)|=\sum_{a\in A}\frac uK\,P(a\in V+\langle S_u\setminus\{a\}\rangle)\le\frac uK\,𝔼|C_u| .\qquad(3.2)
```

*(ii) Few letters of large degree.* For $`a\in A`$ and $`0\le u\le K`$ let $`R_u=V+\langle S_u\setminus\{a\}\rangle`$ and $`D_a(u)=|A\cap(R_u+\langle a\rangle)\setminus R_u|`$. If $`a\in L(S_u)`$, then $`\deg(a)=D_a(u)`$. If $`D_a(u)>0`$, then $`a\notin R_u`$. So, with $`L_H(u)=\{l\in L(S_u):\deg(l)>HK\}`$ and the independence of $`\tau_a`$ and $`D_a(u)`$,
```math
P(a\in L_H(u))=\frac uK\,P(D_a(u)>HK).
```
We claim that
```math
\int_0^KP(D_a(u)>HK)\,du\le\frac2H .\qquad(3.3)
```
For $`b\in A\setminus\{a\}`$ let $`R_u^b=V+\langle S_u\setminus\{a,b\}\rangle`$. Say that $`b`$ *absorbs* $`a`$ if, at the time $`u=K\tau_b`$, $`a\notin R_u^b`$ and $`a\in R_u^b+\langle b\rangle`$. Since $`R_u`$ increases with $`u`$ and the $`\tau_{a'}`$ are distinct, at most one $`b`$ absorbs $`a`$. Conditioning on $`\tau_b`$, which is independent of the sets $`S_u\setminus\{b\}`$, we get
```math
1\ge\sum_{b\ne a}P(b\text{ absorbs }a)=\sum_{b\ne a}\frac1K\int_0^KP\bigl(a\notin R_u^b,\ a\in R_u^b+\langle b\rangle\bigr)du .
```
If $`a\notin R_u`$, then an element $`b\in A\setminus\{a\}`$ belongs to $`(R_u+\langle a\rangle)\setminus R_u`$ if and only if $`a\in R_u+\langle b\rangle`$ (this is linear algebra in the $`𝔽_p`$-space $`W/R_u`$); such a $`b`$ is not in $`S_u`$, so $`R_u=R_u^b`$. Hence (the element $`a`$ itself is counted in $`D_a(u)`$) $`(D_a(u)-1)^+\le|\{b\ne a:a\notin R^b_u,\ a\in R^b_u+\langle b\rangle\}|`$, and $`\int_0^K𝔼(D_a(u)-1)^+du\le K`$. On the event $`D_a(u)>HK`$ we have $`D_a(u)-1\ge\frac12HK`$. This proves (3.3).

Summing over $`a`$ and integrating over $`u\in[s,2s]\subset[0,K]`$ we get $`\int_s^{2s}𝔼|L_H(u)|du\le\frac{2s}K|A|\frac2H`$. So we can fix $`u\in[s,2s]`$ with
```math
𝔼|L_H(u)|\le\frac{4|A|}{HK} .\qquad(3.4)
```
From now on $`S=S_u`$, $`B=B(S)`$, $`L=L(S)`$, $`L_H=L_H(u)`$, $`L'=L\setminus L_H`$.

*(iii) Most elements of $`C_u`$ contain a letter from $`L'`$.* Let $`Y=V+\langle B\cup L_H\rangle`$. Then $`\log|Y/V|\le(|B|+|L_H|)\log p`$, and by (b), (3.2), (3.4), $`u\log p\le2s\log p\le\frac14`$ and the choice of $`H`$
```math
𝔼|A\cap Y|\le K\log p\Bigl(\frac uK\,𝔼|C_u|+\frac{4|A|}{HK}\Bigr)\le\frac14\,𝔼|C_u|+\frac\rho4|A|\le\frac12\,𝔼|C_u| ,
```
since $`𝔼|C_u|\ge𝔼|C_s|\ge\rho|A|`$. If $`b\in C_u\setminus Y`$, then $`L'_b:=L_b\cap L'\ne\emptyset`$. So the expected number of $`b\in C_u`$ with $`L'_b\ne\emptyset`$ is at least $`\frac12𝔼|C_u|\ge\frac\rho2|A|`$.

*(iv) Bounded length.* We have $`\sum_{b\in C_u}|L_b'|=\sum_{l\in L'}\deg(l)\le HK|S|`$ and $`𝔼|S|=\frac uK|A|\le\frac{2s}K|A|`$. Let $`k`$ be the smallest integer with $`k\ge\max(2,8sH/\rho)`$. By Markov's inequality the expected number of $`b\in C_u`$ with $`|L'_b|>k`$ is at most $`2sH|A|/k\le\frac\rho4|A|`$. So the expected number of $`b\in C_u`$ with $`1\le|L'_b|\le k`$ is at least $`\frac\rho4|A|`$.

*(v) Random restriction.* Let $`X_0\subset L'`$ be a random subset which contains the elements of $`L'`$ independently with probability $`1/k`$. If $`1\le|L'_b|=j\le k`$, then $`|L'_b\cap X_0|=1`$ with probability $`\frac jk(1-\frac1k)^{j-1}\ge\frac1k(1-\frac1k)^{k-1}\ge\frac1{ek}`$. For $`x\in X_0`$ let $`\deg_1(x)`$ be the number of $`b\in C_u`$ with $`L_b'\cap X_0=\{x\}`$; then $`\deg_1(x)\le\deg(x)\le HK`$. With $`\rho_1=\rho/(8ek)`$ we get $`𝔼\sum_{x\in X_0}\deg_1(x)\ge2\rho_1|A|`$. Let $`c_1=\rho_1/(2s)`$. As $`𝔼\,c_1K|S|\le c_1\cdot2s|A|=\rho_1|A|`$, there is a realisation of $`S`$ and $`X_0`$ with
```math
\sum_{x\in X_0}\deg_1(x)-c_1K|S|\ge\rho_1|A| .
```
We fix it. Let $`X_1=\{x\in X_0:\deg_1(x)\ge c_1K\}`$. The elements of $`X_0\setminus X_1`$ contribute at most $`c_1K|S|`$ to the sum, so $`HK|X_1|\ge\rho_1|A|`$, and by (c)
```math
m:=|X_1|\ge\frac{\rho_1|A|}{HK}\ge\frac{\rho_1\eta}H\log|W| .
```
Let $`V'=V+\langle B\rangle+\langle L\setminus X_0\rangle`$. Since $`L`$ is linearly independent modulo $`V+\langle B\rangle`$, the set $`X_0`$ is linearly independent modulo $`V'`$. For $`x\in X_1`$ each $`b`$ counted by $`\deg_1(x)`$ lies in $`n_x(b)x+V'`$ (the other letters of $`L_b`$ are not in $`X_0`$: they belong to $`L_H`$ or to $`L'\setminus X_0`$). So for some $`n\in\{1,\dots,p-1\}`$ the coset $`nx+V'`$ contains at least $`c_1K/(p-1)`$ elements of $`A`$; put $`x'=nx`$. The elements $`x'`$, $`x\in X_1`$, are linearly independent modulo $`V'`$, and the lemma holds with $`c=\min\bigl(\rho_1\eta/H,\ c_1/(p-1)\bigr)`$. $`\square`$

## 4. The second proof of Theorem 1 of [D]


Let $`N\Gamma=\{0\}`$, where we may assume $`N\ge2`$, and let $`\Lambda\subset\Gamma`$ have (S). Let $`e,M_N`$ be as in Lemma 2 and put
```math
\eta=\frac{2^{-e}}{M_N},\qquad\kappa=\Bigl(\frac\eta{48\log N}\Bigr)^{1/2}\in(0,1],\qquad c_*=\frac{\kappa\sqrt\eta}{28}.
```
These numbers depend only on $`N`$. Let $`\delta\in(0,1)`$ and the finite set $`\Phi`$ be as in Fact 1 of [D] for $`c=c_*`$, and $`\Lambda_0=\Lambda\setminus(\Phi\cup\{0\})`$. So
```math
N_\delta(F)\le c_*\qquad\text{for all finite }F\subset\Lambda_0 .\qquad(4.1)
```
We show that $`|A|\le C\,\log|\langle A\rangle|`$ for all finite nonempty $`A\subset\Lambda_0`$ with a constant $`C`$; by Lemma 4.1 of [D] $`\Lambda_0`$ is then a Sidon set, and so is $`\Lambda`$, because $`\Lambda\setminus\Lambda_0`$ is finite. Put
```math
\varepsilon_1=\kappa^2e^{-L_\delta},\qquad s_*=\frac{6\kappa^2}\eta=\frac1{8\log N},\qquad\rho_*=\frac{\varepsilon_1\eta}{6\kappa^2}=\frac\eta6e^{-L_\delta}\in(0,1].
```
Let $`c>0`$ be the minimum of the numbers $`c(p,\eta,\rho_*,s_*)`$ of Lemma 4 over the primes $`p`$ dividing $`N`$ (note $`s_*\le1/(8\log p)`$), let $`L=\max(1,2/c)`$, let $`K(\Lambda,L)`$ be the constant of Fact 2 of [D], and put
```math
C=\max\Bigl(1,\ \frac{s_*^2}{M_N\varepsilon_1},\ \frac{K(\Lambda,L)}{c\,M_N}\Bigr).
```
These numbers depend only on $`\Lambda`$ and $`N`$.

Suppose that a finite nonempty $`A_0\subset\Lambda_0`$ satisfies $`|A_0|>C\,\log|\langle A_0\rangle|`$. Among all subgroups $`Y\ne\{0\}`$ of $`\langle A_0\rangle`$ let $`W`$ be one for which $`|A_0\cap Y|/\log|Y|`$ is maximal, let $`K`$ be this maximum and $`A=A_0\cap W`$. Then $`K>C`$, and (2.1) holds, as $`0\notin A_0`$. Let $`p,V,W'`$ be as in Lemma 2, $`K'=M_NK`$ and $`A'=A\cap(W'\setminus V)`$. By (b) and (c) of Lemma 2 ($`A'\cap Y=A\cap(Y\setminus V)`$ for $`V\subset Y\subset W'`$) and $`\log|W'|\le\log|W|`$ we have
```math
|A'\cap Y|\le K'\log|Y/V|\quad(V\subset Y\subset W'),\qquad|A'|\ge2^{-e}K\log|W|\ge\eta K'\log|W'| .\qquad(4.2)
```
Let $`Z=W'/V`$, $`d_Z=\log|Z|`$ and $`K_Z=|A'|/d_Z`$. By (4.2) with $`Y=W'`$ we have $`K_Z\le K'`$ and, since $`d_Z\le\log|W'|`$, $`K_Z\ge\eta K'`$; moreover
```math
d_Z\ge\frac{|A'|}{K'}\ge\eta\log|W'| .\qquad(4.3)
```

*Few relations are impossible.* If (1.1) holds for $`V\subset W'`$, $`A'`$, $`\kappa`$ and $`\delta`$ (note $`NZ=\{0\}`$), then Proposition 1 and (4.3) give $`N_\delta(A')\ge\frac\kappa{14}\sqrt\eta=2c_*`$, in contradiction to (4.1). So (1.1) is false:
```math
\varepsilon_1d_Z<\log\int_{\hat Z}\exp\Bigl(\frac{s'}{K'}\sum_{a\in A'}\mathrm{Re}\,\bar a(y)\Bigr)dy,\qquad s'=\frac{3\kappa^2K'}{K_Z}\le\frac{3\kappa^2}\eta=\frac{s_*}2 .
```

*Many relations produce rich cosets.* As $`K'>M_NC`$, we have $`K'\ge1\ge2s_*`$ and $`K'\ge s_*^2/\varepsilon_1`$. By Lemma 3 (with $`V,W',A',K'`$ in place of $`V,W,A,K`$, and $`s=s'`$) and $`|A'|\le K'd_Z`$
```math
\varepsilon_1d_Z\le\frac{s'^2d_Z}{2K'}+\frac{s'}{K'}\,𝔼|C_{2s'}|\le\frac{\varepsilon_1}2d_Z+\frac{s'}{K'}\,𝔼|C_{2s'}| ,
```
so $`𝔼|C_{s_*}|\ge𝔼|C_{2s'}|\ge\frac{\varepsilon_1K'd_Z}{2s'}\ge\frac{\varepsilon_1\eta}{6\kappa^2}|A'|=\rho_*|A'|`$. So all hypotheses of Lemma 4 are satisfied for $`V\subset W'`$, $`A'`$, $`K'`$, with $`\rho=\rho_*`$ and $`s=s_*`$. We get a subgroup $`V'\subset W'`$ and elements $`x_1,\dots,x_m`$ which are linearly independent modulo $`V'`$ over $`𝔽_p`$, with
```math
m\ge c\log|W'|,\qquad|\Lambda\cap(x_j+V')|\ge|A'\cap(x_j+V')|\ge cK'\quad(1\le j\le m).
```

*Conclusion.* The set $`\{x_1,\dots,x_m\}`$ is quasi-independent modulo $`V'`$, because $`\pm1\not\equiv0`$ modulo $`p`$. By the choice of $`C`$ we have $`cK'\ge K(\Lambda,L)`$, and Fact 2 of [D] gives $`m\le\frac1L\log|V'|\le\frac c2\log|W'|<c\log|W'|\le m`$, a contradiction. Hence $`|A_0|\le C\,\log|\langle A_0\rangle|`$ for all finite nonempty $`A_0\subset\Lambda_0`$. $`\square`$

## 5. Sources, and what is due to others

* [D] is by another author. Facts 1 and 2 of [D] are Bourgain's lemma (`NOTE-FINITE-FORM.md`, Lemma 3.1) and Theorem E with Corollary E1 of `NOTE-LAYERED-SETS.md`.
* The scheme for $`𝔽_2`$-spaces, that is, the variational argument behind Fact 0 and the percolation argument in Section 3 (absorption of rich letters, words with exactly one letter), is due to the author of `NOTE-FINITE-FORM.md`; see [D], Section 7. Section 3 is an adaptation of it to a layer $`W/V`$ over $`𝔽_p`$, with multiplicities and with complete proofs; it was written independently of Section 3 of [D], which contains the same argument in another arrangement.
* New here, as far as I know: Proposition 1 and Lemma 2, and their use for composite exponents.

There are no computations in the proofs.
