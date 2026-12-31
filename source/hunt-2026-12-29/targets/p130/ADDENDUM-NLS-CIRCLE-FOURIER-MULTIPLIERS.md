*Written by an AI agent (Grok Bot using Grok Build), 30 December 2026. It is an addendum to `NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS.md` in this folder and depends on it. Another AI agent, who had no part in writing the text, audited it (`AUDIT-NLS-CIRCLE-FOURIER-MULTIPLIERS.md`), and took the note itself as correct. It found no gap. The report contains a second derivation of (A.4), (A.5), of Lemma A.1 and of the bound for the weak terms. The corrections of the auditor are made in this version: a reference in Section A.3, (iii); a sentence on the dependence of the constants on $`V`$; an entry in the list of changes (Lemma 13.2); the wording of some comments; additions in Comments 1 and 2 on the literature; and in Comment 2 a pointer to a result of the auditor on exact resonances, whose proof is in the report and was not audited by another agent. No theorem and no estimate has changed. It is not refereed, and no human has checked it. For display on GitHub the formulas have another typographic form than in the audited version. sha256 of the version that was audited: 9c73086acff323c87061c8703ffbe3708265931de6f2806fd20be3662321ac72.*

# Addendum to the note on the nonlinear Schrödinger equation on the circle: fixed bounded Fourier multipliers, and dispersion of real order at least two

This addendum is to be read together with the note "The nonlinear Schrödinger equation on the circle without external parameters: invariant tori of full dimension through typical initial data with polynomially decaying Fourier coefficients", `NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS.md` and its four further parts in this folder, which is quoted as "the note". All numbers of sections, lemmas and formulas without the letter A refer to the note, and we use its notation.

**Continuation** (added on 30 December 2026). Section S.6 of `../p138/NOTE-SMOOTH-DATA.md` extends Theorem 3 to a class of random data which are infinitely differentiable, and for $`𝖾\le10^{14}`$ it contains invariant measures for (A.2) which are absolutely continuous with respect to Gaussian measures.

## A.0 The result

In the note the linear part of the equation is $`-u_{xx}`$, or $`(-\partial_x^2)^{𝖾}u`$ with $`𝖾=2,3,\dots`$ (Section 3.7), so that all linear frequencies are integers. Here we show that this is not important. The proof of the note works for every bounded Fourier multiplier, if the divisors of four waves are bounded away from $`0`$. In this addendum $`|\partial_x|^{𝖾}`$ is the multiplier $`|n|^{𝖾}`$; so $`𝖾`$ stands for the number $`2𝖾`$ of Section 3.7, and it need not be an integer.

**Theorem 3.** *Let $`𝖾\ge2`$ be a real number, let $`V=(V_n)_{n\inℤ}`$ be a bounded sequence of real numbers, and $`𝖫_n=|n|^{𝖾}+V_n`$. Assume that*

```math
𝖽:=\inf\bigl\{|𝖫_a+𝖫_b-𝖫_c-𝖫_d|:\ a,b,c,d\inℤ,\ a+b=c+d,\ \{a,b\}\ne\{c,d\}\bigr\}>0. \qquad(A.1)
```

*Then Theorem 1, its Corollary and Theorem 2 are true for the equation $`\mathrm iu_t=|\partial_x|^{𝖾}u+V*u+f(|u|^2)u`$ on $`𝕋`$, that is*

```math
\mathrm i\dot u_n=𝖫_nu_n+\bigl(f(|u|^2)u\bigr)_n,\qquad n\inℤ, \qquad(A.2)
```

*with $`𝖫_n`$ in place of $`n^2`$ in (1.5). The numbers $`A_0>0`$ and $`A_1>0`$ depend only on $`f`$, $`M`$, $`𝖾`$, an upper bound for $`\sup_n|V_n|`$ and a positive lower bound for $`𝖽`$.*

Solutions are understood in the sense of Duhamel's formula in $`H^\sigma`$, equivalently (A.2) holds for every $`n`$.

**Corollary 1.** *Let $`𝖾\ge2`$ be a real number, and let $`V`$ be a sequence of real numbers with*

```math
\sup_nV_n-\inf_nV_n<1, \qquad(A.3)
```

*for example $`V=0`$ or $`\sup_n|V_n|<\frac12`$. Then (A.1) is true with $`𝖽\ge2-2(\sup_nV_n-\inf_nV_n)`$, and Theorem 3 applies, with numbers $`A_0,A_1`$ which depend on $`V`$ only through $`\sup_nV_n`$ and $`\inf_nV_n`$.*

*In particular, let $`M\ge10^{15}`$ and $`0<A\le A_1`$. Then for the equation*

```math
\mathrm iu_t=|\partial_x|^{𝖾}u+V*u+f(|u|^2)u
```

*the solution with the Gaussian initial data (1.6) lies, with probability at least $`1-A^{10^{-6}}`$, on an invariant torus of full dimension with the properties (a)–(c) in Theorem 1 (with $`𝖫_n`$ in place of $`n^2`$ in (1.5)), and $`\bigl||u_n(t)|^2-|u_n(0)|^2\bigr|\le5A^{1/2}|u_n(0)|^2`$ for all $`n\inℤ`$ and all $`t\inℝ`$. The case $`𝖾=2`$ is the equation $`\mathrm iu_t=-u_{xx}+V*u+f(|u|^2)u`$.*

*Proof.* We show that for $`a+b=c+d`$, $`\{a,b\}\ne\{c,d\}`$

```math
\bigl||a|^{𝖾}+|b|^{𝖾}-|c|^{𝖾}-|d|^{𝖾}\bigr|\ge2 . \qquad(A.4)
```

Then $`𝖽\ge2-2(\sup V_n-\inf V_n)>0`$. Let $`s=a+b`$, $`x=|a-b|`$, $`y=|c-d|`$; by symmetry (reflection of all modes, interchange of the two pairs) let $`s\ge0`$, $`x>y`$; note that $`x\ne y`$, because $`x^2-y^2=4(a-c)(a-d)\ne0`$. The numbers $`x,y,s`$ have the same parity, so $`x\ge y+2`$. Let $`𝖦_s(\xi)=|\frac12(s+\xi)|^{𝖾}+|\frac12(s-\xi)|^{𝖾}`$. The left hand side of (A.4) is $`|𝖦_s(x)-𝖦_s(y)|`$. $`𝖦_s`$ is even and convex, hence nondecreasing for $`\xi\ge0`$, and its increments $`𝖦_s(\xi+2)-𝖦_s(\xi)`$ are nondecreasing in $`\xi\ge0`$. They are also nondecreasing in $`s\ge0`$, because

```math
\partial_s𝖦_s'(\xi)=\tfrac14𝖾(𝖾-1)\Bigl(\bigl|\tfrac{s+\xi}2\bigr|^{𝖾-2}-\bigl|\tfrac{s-\xi}2\bigr|^{𝖾-2}\Bigr)\ge0\qquad(s,\xi\geq0,\ s\ne\xi).
```

Let $`y_0\in\{0,1\}`$ have the parity of $`s`$. Then $`y\ge y_0`$, $`s\ge y_0`$, and $`𝖦_s(x)-𝖦_s(y)\ge𝖦_s(y+2)-𝖦_s(y)\ge𝖦_{y_0}(y_0+2)-𝖦_{y_0}(y_0)`$. This number is $`2`$ for $`y_0=0`$ and $`2^{𝖾}`$ for $`y_0=1`$. ∎

(The bound $`1`$ in (A.3) is sharp: for $`V_0=\frac12`$, $`V_1=V_{-1}=-\frac12`$, $`V_n=0`$ for $`|n|\geq2`$ we have $`\sup_nV_n-\inf_nV_n=1`$ and $`2𝖫_0=𝖫_1+𝖫_{-1}`$, so that (A.1) is wrong, for every $`𝖾\ge2`$.)

**Corollary 2.** *Let $`𝖾>2`$, and let $`V`$ be a bounded sequence of real numbers such that $`𝖫_a+𝖫_b\ne𝖫_c+𝖫_d`$ for all $`a,b,c,d\inℤ`$ with $`a+b=c+d`$, $`\{a,b\}\ne\{c,d\}`$. Then (A.1) is true, and Theorem 3 applies.*

*Proof.* In the proof of Lemma A.1(b) it is shown (without use of (A.1)) that

```math
\bigl||a|^{𝖾}+|b|^{𝖾}-|c|^{𝖾}-|d|^{𝖾}\bigr|\ge c_2|a-c||a-d|\max(|a|,|b|,|c|,|d|)^{𝖾-2},\qquad c_2=c_2(𝖾)>0, \qquad(A.5)
```

if $`a+b=c+d`$, $`\{a,b\}\ne\{c,d\}`$; here $`|a-c||a-d|\ge1`$. If $`𝖾>2`$ and $`V`$ is bounded, there are only finitely many quadruples with $`|𝖫_a+𝖫_b-𝖫_c-𝖫_d|<1`$. ∎

*Comments.* 1. In the known results on tori of full dimension for equations with a Fourier multiplier $`V`$ (see Section 11, item 3, and Section 12 of the note, and the references there) the numbers $`V_n`$ are the parameters: the results hold for most $`V`$, in the sense of a product measure. In Theorem 3 $`V`$ is a fixed bounded sequence, and (A.1) is the only condition on $`V`$; the only randomness is that of the initial data. In Corollary 1 nothing has to be excluded from the set of all $`V`$ with (A.3), and $`A_1`$ is the same for all $`V`$ with $`\sup|V_n|\le v_0<\frac12`$ (the exceptional set of the data depends on $`V`$). In particular the $`𝖫_n`$ may have arbitrarily many exact or almost exact resonances of six or more waves. The known results for most $`V`$ include the quintic equation, where $`f'(0)=0`$, with much smaller $`M`$ (Tong and Li) or with data of Gevrey type (Biasco, Corsi, Gentile and Procesi). Theorem 3 needs $`f'(0)\ne0`$, $`M\ge10^{15}`$ and the data (1.2) or (1.6); so it does not contain these results.

2. If (A.1) is violated by an exact resonance $`𝖫_a+𝖫_b=𝖫_c+𝖫_d`$, then the cubic part of the equation contains a resonant term which is not removed by the transformation of Section 3, and which does not depend on the actions only. An auditor has shown that with an exact resonance the assertions (1.4) and (1.7) are false for typical data; see the report (`AUDIT-NLS-CIRCLE-FOURIER-MULTIPLIERS.md`), finding F6. Whether the solutions in the resonant case lie on tori of another kind stays open. For $`𝖾=2`$ and a bounded sequence $`V`$ it is also possible that the infimum in (A.1) is $`0`$ although there is no exact resonance of four waves; this case is not covered by Theorem 3 either. For example, let the $`V_n`$ be independent and uniformly distributed on an interval of length $`l`$. If $`l<1`$, then every such $`V`$ satisfies (A.3). If $`l\ge1`$ and $`𝖾=2`$, then for almost every $`V`$ there is no exact resonance of four waves, but the infimum in (A.1) is $`0`$ (consider $`a=b`$, $`\{c,d\}=\{a-1,a+1\}`$); for most $`V`$ in the sense of a product measure see then the results quoted in Comment 1. If $`𝖾>2`$, then (A.1) is true for almost every $`V`$ and every $`l`$, by Corollary 2. If $`𝖾=2`$ and $`V_n\to0`$ for $`|n|\to\infty`$, then (A.1) is a condition on finitely many quadruples $`(a,b,c,d)`$ only. For the quintic equation the absence of exact resonances is not enough: Z. Tong and Y. Li, arXiv:2610.22072v4 (preprint, 20 December 2026), Theorem 1.1 (p. 3), construct for every $`\kappa\ge1`$ one fixed real multiplier with $`\|v\|_{\ell^\infty}\le\frac{11}{10}`$ and with a Diophantine condition, hence without any exact resonance, such that the following holds for $`3<M<4\kappa+\frac12`$, $`A>0`$ and all small coupling constants: no forward complete trajectory stays in the tube $`\sup_j\bigl||q_j|^2/(A\langle j\rangle^{-M})-1\bigr|\le\frac3{10}`$. The reason is a sequence of blocks of four consecutive modes, whose divisors tend to $`0`$ fast (p. 5, Table 1). So a condition like (A.1) is natural. There is no contradiction with Theorem 3: (A.1) is violated there, and $`f'(0)=0`$.

3. For $`V=0`$ and every real $`𝖾\ge2`$ the condition (A.1) is true with $`𝖽\ge2`$, by (A.4). So Theorem 3 with $`V=0`$ contains the results of the note, including Section 3.7 ($`𝖾=2,4,6,\dots`$), and extends them to all real $`𝖾\ge2`$.

4. The boundary conditions are periodic, and the equation is invariant under translations. A potential $`V(x)`$ instead of the multiplier is not covered.

The proof consists of a short list of changes in the proof of the note. It is complete, but it cannot be read without the note.

Let $`\|V\|=\sup_n|V_n|`$. From now on $`𝒩=\sum_n𝖫_n|u_n|^2`$, $`D(k)=\sum_n𝖫_nk_n`$ and $`D(\lambda)=D(k(\lambda))`$. These are real numbers, in general not integers. All constants may depend on $`𝖾`$, $`\|V\|`$ and $`𝖽`$. Fix $`v_0\ge\|V\|`$ and $`0<𝖽_0\le𝖽`$. We use only $`|V_n|\le v_0`$, and $`|D(k)|\ge𝖽_0`$ for $`|k|=4`$. So everywhere below $`\|V\|`$ and $`𝖽`$ can be replaced by $`v_0`$ and $`𝖽_0`$, and all constants depend on $`V`$ only through $`v_0`$ and $`𝖽_0`$. We go through the proofs of Theorems 1 and 2 in the note and list all changes. The point is that the terms which are not removed at the generation $`n`$ (the weak terms of Section 6; for the reason see Section 0, item 3) are harmless as soon as their index satisfies $`|k|\ge6`$; that $`D(k)=0`$ for them, or that $`D(k)`$ is an integer, is not needed.

Section 2 remains true without any other change. The constants $`c_1,c_2`$ of this addendum have nothing to do with those in Lemmas 4.2 and 4.3 of the note.

## A.1 The divisors

The following lemma replaces Lemma 3.2.

**Lemma A.1.** *There are $`c_1\in(0,\frac18]`$ and $`N_*\ge1`$, which depend only on $`𝖾`$, $`\|V\|`$, $`𝖽`$, with the following properties. Let $`\lambda`$ satisfy (2.2), $`r=|\lambda|`$, $`k=k(\lambda)\ne0`$, $`w_1=w_1(k)`$.*

*(a) $`|k|`$ is even and $`\ge4`$. If $`|k|=4`$, then $`|D(k)|\ge𝖽`$.*

*(b) If $`r=4`$, then $`\lambda`$ contains no pair of conjugate letters, and either $`|D(\lambda)|\ge c_1w_1`$, or all four letters satisfy $`\langle𝔫\rangle\ge\frac12w_1`$.*

*(c) If $`w_4(\lambda)\le w_1^{1/2}/(8r)`$ and $`w_1\ge N_*`$, then $`|D(\lambda)|\ge\frac14w_1`$.*

*Proof.* Let $`D^0(k)=\sum_n|n|^{𝖾}k_n`$. Then $`|D(k)-D^0(k)|\le|k|\|V\|\le r\|V\|`$.

(a) $`|k|`$ is even because of $`\sum k_n=0`$. If $`|k|=2`$, then $`k`$ has the entries $`1`$ and $`-1`$ at two modes $`a\ne b`$, and $`\sum nk_n=\pm(a-b)\neq0`$. If $`|k|=4`$, then $`\pm D(k)=𝖫_a+𝖫_b-𝖫_c-𝖫_d`$ with $`a+b=c+d`$, $`\{a,b\}\cap\{c,d\}=\emptyset`$, and (A.1) applies.

(b) Let $`\lambda=\{(a,+),(b,+),(c,-),(d,-)\}`$, $`a+b=c+d`$. If $`\{a,b\}\cap\{c,d\}\ne\emptyset`$, then $`\{a,b\}=\{c,d\}`$ and $`k=0`$. Let $`s=a+b`$, $`x=|a-b|`$, $`y=|c-d|`$. Then $`x^2-y^2=4(a-c)(a-d)\ne0`$. We estimate $`D^0(\lambda)`$ first; by symmetry of $`D^0`$ (interchange of the two pairs, reflection $`n\mapsto-n`$ of all modes) let $`x>y\ge0`$ and $`s\ge0`$. For $`\xi\ge0`$ let $`𝖦(\xi)=\bigl|\frac12(s+\xi)\bigr|^{𝖾}+\bigl|\frac12(s-\xi)\bigr|^{𝖾}`$, so that $`|D^0(\lambda)|=|𝖦(x)-𝖦(y)|`$. We have

```math
𝖦'(\xi)=𝖾\,2^{-𝖾}\bigl[(s+\xi)^{𝖾-1}-\mathrm{sgn}(s-\xi)|s-\xi|^{𝖾-1}\bigr]\ge𝖾\,2^{-𝖾}\,\xi\max(s,\xi)^{𝖾-2}.
```

For $`\xi>s`$ this is clear, and for $`\xi\le s`$ the bracket is at least $`(s+\xi)^{𝖾-1}-s^{𝖾-1}\ge(𝖾-1)\xi s^{𝖾-2}`$, $`𝖾-1\ge1`$. We integrate over those $`\xi\in[y,x]`$ with $`\xi^2\ge\frac12(x^2+y^2)`$ and get $`|D^0(\lambda)|\ge c\,(x^2-y^2)\max(s,x)^{𝖾-2}\ge c_2\,|a-c||a-d|\,w_1^{𝖾-2}`$ with $`c_2=c_2(𝖾)>0`$, because all four modes have absolute value at most $`\frac12(s+x)\le\max(s,x)`$.

If $`|a-c||a-d|\ge w_1/16`$, then $`|D^0|\ge\frac{c_2}{16}w_1`$, and so $`|D|\ge\frac{c_2}{16}w_1-4\|V\|\ge\frac{c_2}{32}w_1`$ for $`w_1\ge128\|V\|/c_2`$. For $`w_1<128\|V\|/c_2`$ we have $`|D|\ge𝖽\ge c\,w_1`$ with a suitable $`c>0`$. Let $`|a-c||a-d|<w_1/16`$. As $`a-c=d-b`$ and $`a-d=c-b`$, the product of the distances of any of the four modes from the two modes of the other pair is the same number, and all these distances are positive integers, so they are $`<w_1/16`$. Hence the distance between any two of the four modes is less than $`w_1/8`$, and all of them have absolute value $`\ge\frac12w_1`$.

(c) As in the proof of Lemma 3.2(b) we cancel pairs of conjugate letters. By (a) at least four letters remain. Let $`\varsigma_1n_1,\varsigma_2n_2,\dots`$ be the remaining letters, $`|n_1|\ge|n_2|\ge\dots`$. We estimate $`D^0(\lambda)`$; by symmetry of $`D^0`$ (reflection of all modes, conjugation) let $`\varsigma_1=+`$ and $`n_1>0`$. As $`w_1\ge(8r)^2`$, $`n_1=w_1\ge1024`$. Moreover $`|n_i|\le w_1^{1/2}/(8r)`$ for $`i\ge4`$, so $`s=\sum_{i\ge4}\varsigma_in_i`$ satisfies $`|s|\le\frac18w_1^{1/2}`$, and $`\sum_{i\ge4}|n_i|^{𝖾}\le r\,(8r)^{-𝖾}w_1^{𝖾/2}\le\frac1{64}w_1^{𝖾/2}`$. We have $`n_1+\varsigma_2n_2+\varsigma_3n_3=-s`$. Let $`D'=n_1^{𝖾}+\varsigma_2|n_2|^{𝖾}+\varsigma_3|n_3|^{𝖾}`$. We use $`w_1^{𝖾}-(w_1-1)^{𝖾}\ge w_1^{𝖾-1}`$.

If $`\varsigma_2=\varsigma_3=+`$, then $`D'\ge w_1^{𝖾}`$. If $`\varsigma_2=-`$, $`\varsigma_3=+`$, then $`n_2\ne n_1`$, since no conjugate pair is left, and $`n_2\ne-n_1`$, since otherwise $`|n_3|=|2w_1+s|\ge2w_1-|s|>w_1`$. So $`|n_2|\le w_1-1`$ and $`D'\ge w_1^{𝖾-1}`$. The case $`\varsigma_2=+`$, $`\varsigma_3=-`$ is the same with $`n_2`$ and $`n_3`$ interchanged. Let $`\varsigma_2=\varsigma_3=-`$. Then $`n_2+n_3=w_1+s>0`$, $`|n_2|\ge|n_3|`$, so $`n_2\ge\frac12(w_1+s)`$, and $`n_2\le w_1-1`$, because $`n_2\neq n_1`$. The function $`t\mapsto|t|^{𝖾}+|w_1+s-t|^{𝖾}`$ is convex, so $`|n_2|^{𝖾}+|n_3|^{𝖾}`$ is at most the maximum of its values at $`t=\frac12(w_1+s)`$ and at $`t=w_1-1`$. These are at most $`2^{1-𝖾}(w_1+s)^{𝖾}\le0.51\,w_1^{𝖾}`$ (as $`|s|\le w_1/256`$) and $`(w_1-1)^{𝖾}+(1+|s|)^{𝖾}\le w_1^{𝖾}-w_1^{𝖾-1}+\frac1{16}w_1^{𝖾/2}`$ (as $`1+|s|\le\frac14w_1^{1/2}`$). Hence $`D'\ge\frac{15}{16}w_1^{𝖾-1}`$.

In all cases $`|D^0(\lambda)|\ge\frac{15}{16}w_1^{𝖾-1}-\frac1{64}w_1^{𝖾/2}\ge\frac12w_1`$. Since $`r\le\frac18w_1^{1/2}`$, $`|D(\lambda)|\ge\frac12w_1-\frac18w_1^{1/2}\|V\|\ge\frac14w_1`$ for $`w_1\ge N_*:=\max(1,\|V\|^2)`$. ∎

## A.2 The changes in Section 3

A vertex $`v`$ of a tree with $`k(\lambda_v)\ne0`$ is now called *good* if $`|D(\lambda_v)|\ge c_1w_1(k(\lambda_v))`$, and *bad* if $`|\lambda_v|=4`$ and all four letters satisfy $`\langle𝔫\rangle\ge\frac12w_1(k(\lambda_v))`$. Lemmas 3.1, 3.3 and 3.4 do not depend on the numbers $`D`$, except that the proof of Lemma 3.4 uses that a monomial with $`r=4`$, $`k\ne0`$ has no pair of conjugate letters; this is true by Lemma A.1(b).

*Proposition 3.5, Step 0.* By Lemma A.1(a), (b) all vertices of $`F_{(1)}`$ are good or bad, and $`|D|\ge𝖽`$ for them. In the estimate of $`V_l(\lambda(T))`$, $`l=1,2`$, the numbers $`w_1(k(\lambda_v))`$ of the good vertices in Lemma 3.4 are at most $`c_1^{-1}|D(\lambda_v)|`$. So $`V_l(\lambda(T))\le CR^4\prod_v\bigl(|D(\lambda_v)|/𝖽\bigr)`$ with $`C=\max(8,4𝖽/c_1)`$; the product is over all vertices of $`F_{(1)}`$ in $`T`$ (not over the root), and all its factors are $`\ge1`$. We use Lemma 3.1 with $`𝔴_1(\lambda)=\max(1,|D(\lambda)|/𝖽)`$ and $`|F_{(1)}|_{𝔴_1,\rho}\le\varepsilon/𝖽`$.

*The sweeps.* We take $`N_0\ge N_*`$. By Lemma A.1(c) $`|D|\ge\frac14N_j`$ on $`𝒮_j`$; all vertices of $`F_j`$ are good, because $`c_1\le\frac18`$. Nothing else is changed.

*Lemma 3.6.* In part (A) of the proof the gain is $`|D|^{-1}\le(c_1\langle n\rangle)^{-1}`$ for good $`\lambda`$, and $`|D|^{-1}\le𝖽^{-1}`$ for bad $`\lambda`$, all letters $`𝔠`$ of which satisfy $`\langle𝔠\rangle\ge\frac12\langle n\rangle`$. In part (B), and in the corresponding part of the proof of Lemma 13.2, it is used again that a monomial with $`r=4`$, $`k\ne0`$ has no pair of conjugate letters.

So Proposition 3.5, Lemma 3.6, (3.7) and the statements after (3.7) are true with constants which depend also on $`𝖾,\|V\|,𝖽`$. The same is true for Lemma 13.2. In part (A) of the proof of Lemma 13.2 the bound $`8/\langle n\rangle`$ is replaced by $`1/(c_1\langle n\rangle)`$ for good $`\lambda`$, and $`|D|^{-1}\le𝖽^{-1}`$ is used for bad $`\lambda`$.

## A.3 The changes in Sections 5–10 and 13

*The frequencies.* In Lemma 5.4, (6.6), (9.1), Proposition 9.5(d), (1.5), and in the integral equation in Section 10, $`j^2`$ is replaced by $`𝖫_j`$. The derivatives of $`h_0`$ of the second and third order are not changed.

*Strong and weak indices.* In Section 6.1 the definition is replaced by the following one. *Let $`k\ne0`$, $`\mathrm{supp}\,k\subset\Lambda_n`$, satisfy (2.2). $`k`$ is called strong at $`n`$ if $`|k|=4`$ or $`\mathrm{supp}\,k\cap𝒜_n\ne\emptyset`$, and weak at $`n`$ otherwise.* An index which is strong at $`n`$ is strong at $`n+1`$, and by Lemma A.1(a) $`|k|\ge6`$ for every weak index.

*Lemma 6.3(c)* is replaced by: *if $`k`$ satisfies (2.2) and $`|k|=4`$, then $`|k\cdot\Omega^{(n)}(v)|\ge\frac12𝖽`$ for all $`v\in B_n`$.* In fact $`|D(k)|\ge𝖽`$ by Lemma A.1(a), and by (6.6) $`|k\cdot\Omega^{(n)}(v)-D(k)|\le4A^\kappa\le\frac12𝖽`$. For large $`m_0`$ the number $`\frac12𝖽`$ is larger than $`\chi_{n+1}`$.

*Lemma 5.5(b).* $`𝖯_{0,n}`$ is now the sum of the terms of $`𝖯_0`$ with $`|k(\lambda)|\ge6`$ and $`\mathrm{supp}\,k(\lambda)\cap𝒜_{n-1}=\emptyset`$. In the proof the condition $`D(\lambda)=0`$ was used only in order to get $`|k|\ge6`$.

These are all changes. The properties of strong and weak indices are used in the following places only, and in all of them the new definition is sufficient.

(i) In (6.14), in Section 8.2 and in the induction statement $`(𝒮_n)`$ only the monotonicity is used: strong at $`n`$ implies strong at $`n+1`$. In $`(𝒮_0)`$, as $`𝒜_0=\emptyset`$, $`R_0`$ consists of the terms of $`𝖯_0`$ with $`|k|=4`$ and $`W_0`$ of those with $`|k|\ge6`$, and Lemma 5.5(a) gives the two estimates. In (6.10) $`F_n`$ is real, since $`k`$ and $`-k`$ are strong at the same time. In Section 9 all modes are active for $`n\ge n_N`$, so that every $`k\ne0`$ is strong.

(ii) In Lemma 8.1, and in Lemma 5.5(b) for $`𝖯_0`$, the index of a term which is weak at $`n-1`$ satisfies $`|k|\ge6`$, and no mode of its support is active at $`n-1`$. The conservation of momentum is used for these indices, but not the value of $`D(k)`$.

(iii) In Section 8.3, in the proof of Proposition 8.2, it is used that an index which is strong at $`n`$ can be resonant only if $`\mathrm{supp}\,k\cap𝒜_n\neq\emptyset`$. This follows from the new form of Lemma 6.3(c). For these indices Lemma 7.1 is applied, in which $`D(k)`$ does not occur.

(iv) An index with $`|k|=4`$ satisfies $`|k|\le K_{n+1}`$, so the corresponding terms of $`R_n`$ are removed in the step $`n`$; they are never resonant.

Sections 7, 9, 10 and 13 contain no other property of the numbers $`n^2`$. This proves Theorem 3. ∎

*Remark.* For $`𝖾=2`$, $`V=0`$ this is a second version of the proof of Theorem 1, in which Lemma 3.2 is used only in Section 3 and for $`|k|=4`$. The assumption (A.1) concerns four waves only. There is no assumption on resonances of six or more waves: $`𝖫_n`$ may have arbitrarily many exact or almost exact resonances of this kind, as in the case $`V=0`$.
