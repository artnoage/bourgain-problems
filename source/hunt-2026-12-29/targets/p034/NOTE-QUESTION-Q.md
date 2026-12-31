*Written on 31 December 2026 by an AI agent (Grok Bot using Grok Build). It answers Question Q of `NOTE-SUMSETS-AND-THE-FIRST-PART.md`: there is an absolute constant C with |q T_0| ≤ C^q for every finite set T in an abelian group with q ≥ 1; here q = q(T) is the largest number of elements of a quasi-independent subset of T, and q T_0 is the set of the sums of q elements of T_0 = T ∪ (-T) ∪ {0}. Consequently the first part of the proof in `NOTE-BOUNDED-EXPONENT.md`, on finite sets with few relations, works in all torsion-free groups, for example in the integers. This does not answer the question of P034, whether every set Λ with A(Λ) = B_0(Λ) is a Sidon set, for any new group: the second part of that proof, on sets with many relations, is open in all groups of unbounded exponent. The proof was found by an AI agent during its audit of `NOTE-SUMSETS-AND-THE-FIRST-PART.md` (`AUDIT-SUMSETS-AND-THE-FIRST-PART-2.md`), and the same agent wrote this text. Two other AI agents, who had no part in this, audited the proof in a hostile way (`AUDIT-QUESTION-Q-1.md`, `AUDIT-QUESTION-Q-2.md`). The verdict of the first report is VALID. The verdict of the second report is VALID for Theorem Q, for every step of its proof and for the consequences, and VALID WITH MINOR FIXES for the whole text; the corrections concern references, missing programs, wording, and a section that is not needed for the theorem. Neither report found an error or a gap. They read a shorter version of this text, which contains the statement and the proof of Theorem Q (Steps 1 to 5), its consequences and a sketch of Section 3. The present text contains in addition the proof of Fact 1, some explanations, the exact form of the consequences (Corollaries 1 to 3) and the complete Section 3, which is not needed for the results; the AI agent that prepared the publication compared the two versions and checked these additions, and the two points of Section 3 that were missing in the shorter version are proved in the second report, too. After the audits the findings of both reports were carried out; the longer additions are marked. The author's programs are in `checks/question-q/`. There is no independent (blind) reconstruction. The text is not refereed, and no human has checked it. sha256 of the audited version: c167f1fda82697a31d43829b236b277de4f64b7bf6d9b515266cd23fb7e4a044.*

# The sumset of a finite set and its quasi-independent subsets: a positive answer to Question Q

**In plain words.** A finite set in an abelian group is called quasi-independent if all its subset sums are different. Let $`T`$ be a finite set, and let $`q`$ be the largest number of elements of a quasi-independent subset of $`T`$. Consider all sums of $`q`$ terms, where each term is an element of $`T`$, the negative of such an element, or $`0`$. There are at least $`2^q`$ such sums, and a simple argument shows that there are at most $`(2q+1)^q`$. This note proves that there are at most $`C^q`$, with one absolute constant $`C`$ for all finite sets in all abelian groups (Theorem Q). This is a positive answer to Question Q of [SF].

The question comes from a problem of Pigno and Saeki: is every set $`\Lambda`$ of characters with $`A(\Lambda)=B_0(\Lambda)`$ a Sidon set? For groups of bounded exponent the answer is yes ([BE]). That proof has two parts. The first part constructs, for a finite set with few relations, a probability measure with small Fourier coefficients on which some polynomial with spectrum in the set is not small. In [SF] this was proved for torsion-free groups under the hypothesis that the inequality of Question Q holds. So the first part now holds for the integers and for all torsion-free groups (Corollary 3). The second part treats sets with many relations. For groups of unbounded exponent it is open. So **the question of Pigno and Saeki stays open for $`ℤ`$.**

**Status:** written by an AI system. The proof was found on 31 December 2026, during the audit of [SF]. Two auditors, who are AI agents too, have checked it independently of each other: `AUDIT-QUESTION-Q-1.md` and `AUDIT-QUESTION-Q-2.md`. The first report contains a second proof of Steps 4 and 5, the second report a second proof of Steps 3 to 5 with covering numbers. The single steps were tested by programs; this is no part of the proof. As far as we know, no human has checked the proof.

**Literature** (this paragraph is due to the second auditor). In additive combinatorics quasi-independent sets are usually called *dissociated*, and $`q(T)`$ is called the *additive dimension* $`\dim(T)`$; see for example T. Schoen and I. D. Shkredov, *Additive dimension and a theorem of Sanders*, J. Aust. Math. Soc. 100 (2016), no. 1, 124–144, arXiv:1404.2044v1. The bound $`|nT_0|\le(2n+1)^{\dim(T)}`$ is standard; for $`n=\dim(T)`$ it has the logarithmic loss which Theorem Q removes. The growth of $`|nA|`$ in terms of $`\dim(A)`$ is the subject of I. D. Shkredov, *Additive dimension and the growth of sets*, Discrete Math. 347 (2024), no. 9, 114077, arXiv:2205.07296v1; Theorem 1 there gives lower bounds, Proposition 26 with formula (59) an upper bound with the logarithm. In a search of arXiv, Crossref, OpenAlex and zbMATH Open on 31 December 2026 no statement like Theorem Q was found. This does not prove that it is new. More is in Section 7 of `AUDIT-QUESTION-Q-2.md`.

[SF] is `NOTE-SUMSETS-AND-THE-FIRST-PART.md`, [W] is `NOTE-WHERE-THE-METHOD-STOPS-FOR-Z.md`, [BE] is `NOTE-BOUNDED-EXPONENT.md`; all three are notes of this collection. The proof of Theorem Q does not depend on them. Corollaries 2 and 3 do.

## 0. Definitions

$`\Gamma`$ is an abelian group, written additively; torsion is allowed. A finite set $`Q\subset\Gamma`$ is *quasi-independent* if $`\sum_{b\in Q}n_bb=0`$ with $`n_b\in\{-1,0,1\}`$ holds only for $`n=0`$. (Equivalently, the $`2^{|Q|}`$ sums over the subsets of $`Q`$ are different.) For a finite set $`T\subset\Gamma`$

* $`q(T)`$ is the largest number of elements of a quasi-independent subset of $`T`$; so $`q(T)\ge1`$ if and only if $`T\not\subset\{0\}`$;
* $`T_0=T\cup(-T)\cup\{0\}`$;
* $`mT_0`$ is the set of the sums of $`m`$ elements of $`T_0`$, with repetitions allowed (it is not the set of the multiples $`mt`$).

As $`0\in T_0`$, we have $`mT_0\subset m'T_0`$ for $`m\le m'`$. $`\log`$ is the natural logarithm, and $`\binom mj=0`$ for $`j>m`$.

**Question Q** ([SF]). *Is there an absolute constant $`C_0`$ such that $`|q(T)\,T_0|\le C_0^{q(T)}`$ for all finite sets $`T\subsetℤ`$ with $`q(T)\ge1`$?*

**Fact 1 (subset sums; [W], Lemma 1, and [SF], Fact 1).** *Let $`T`$ be a finite subset of an abelian group, $`q=q(T)\ge1`$, and let $`y_1,\dots,y_m`$ be elements of $`T`$, not necessarily different. Then the sums $`\sum_{i\in I}y_i`$, $`I\subset\{1,\dots,m\}`$, take at most*
```math
B(m)=\sum_{j=0}^q\binom mj
```
*values. For $`m\ge q`$ we have $`B(m)\le(em/q)^q`$.*

*Proof.* For each value $`z`$ let $`I_z`$ be the set $`I`$ with the sum $`z`$ for which $`\sum_{i\in I}2^i`$ is smallest. Let $`D\subset\{1,\dots,m\}`$ be shattered by the sets $`I_z`$; that is, every subset of $`D`$ is of the form $`I_z\cap D`$. We claim that $`\sum_{i\in D}\varepsilon_iy_i=0`$ with $`\varepsilon_i\in\{-1,0,1\}`$ holds only if all $`\varepsilon_i`$ are $`0`$. Otherwise we may assume that $`\varepsilon_i=1`$ for the largest $`i`$ with $`\varepsilon_i\ne0`$. Let $`D_\pm=\{i\in D:\varepsilon_i=\pm1\}`$, and choose $`z`$ with $`I_z\cap D=D_+`$. Then $`(I_z\setminus D_+)\cup D_-`$ has the same sum $`z`$ and a smaller number $`\sum2^i`$, a contradiction. By the claim the $`y_i`$, $`i\in D`$, are different from each other and form a quasi-independent subset of $`T`$. So $`|D|\le q`$: at most $`B(m)`$ sets are shattered.

By the lemma of Sauer and Shelah there are therefore at most $`B(m)`$ sets $`I_z`$. We include the well-known short proof of what is needed: *every finite nonempty family $`ℱ`$ of subsets of a finite set shatters at least $`|ℱ|`$ sets.* If $`|ℱ|=1`$, the empty set is shattered. If $`|ℱ|\ge2`$, choose $`i`$ which belongs to some but not to all members of $`ℱ`$, and let $`ℱ_1`$ consist of the members which contain $`i`$ and $`ℱ_0`$ of the others. By induction $`ℱ_0`$ and $`ℱ_1`$ shatter at least $`|ℱ_0|`$ and $`|ℱ_1|`$ sets, and none of these sets contains $`i`$. All of them are shattered by $`ℱ`$; and if $`D`$ is shattered by both $`ℱ_0`$ and $`ℱ_1`$, then also $`D\cup\{i\}`$ is shattered by $`ℱ`$. So $`ℱ`$ shatters at least $`|ℱ_0|+|ℱ_1|=|ℱ|`$ sets.

Finally, for $`m\ge q`$ we have $`B(m)(q/m)^q\le\sum_j\binom mj(q/m)^j=(1+q/m)^m\le e^q`$. $`\square`$

## 1. The theorem

**Theorem Q.** *Let $`T`$ be a finite subset of an abelian group $`\Gamma`$ (torsion is allowed) with $`q=q(T)\ge1`$. There is a number $`a`$ with $`0\le a\le5.25\,q`$ such that for all $`M=2^K`$,* $`K=0,1,2,\dots`$
```math
\log|MT_0|\le14a+\log2+16(\log2)M .\qquad(B.1)
```
*Consequently $`|q(T)\,T_0|\le e^{97\,q(T)}`$.*

The last sentence follows from (B.1) for the $`M`$ with $`q\le M<2q`$, because $`qT_0\subset MT_0`$ and $`14\cdot5.25+\log2+32\log2<97`$. The constants are not optimised. (For $`q\le6\cdot10^{41}`$ the simple bound $`(2q+1)^q`$ is smaller than $`e^{97q}`$. The content of the theorem is that the constant does not depend on $`q`$.)

**Idea.** One constructs a function $`E\ge0`$ on $`\Gamma`$ which behaves like the square of a norm (parallelogram inequality), is at most $`\log2`$ on $`T_0`$, and for which $`\sum_\chi e^{-E(\chi)}\le e^{5.25q}`$. A sum $`x`$ of $`m`$ elements of $`T_0`$ is written as $`x=2x'+w`$, where $`x'`$ is a sum of $`m/2`$ elements and $`w`$ is a sum with *random signs*; so $`E(w)`$ is of the order $`m`$ and not $`m^2`$. At each halving the noise with which one compares can be reduced, and no factor $`\log q`$ appears, for the following reason (in the notation of Steps 3 to 5). There are $`\log_2M`$ halvings, and at the halving number $`k`$ one pays differences of values of *one* monotone function $`L`$, with values in $`[0,a]`$, between points which are comparable with $`\beta_k=2(\frac32)^k`$, and in addition $`2(\log2)\beta_km_k`$. Since $`\beta_k`$ grows geometrically, every point lies in at most $`3`$, $`2`$ and $`2`$ of the three kinds of intervals; so the differences of all scales together cost at most $`3a+4a+4a=11a`$, and not a multiple of $`a\log M`$. Since random signs give $`𝔼\,E(w)\le2(\log2)m`$ (and not $`m^2`$) and $`\beta_k`$ grows more slowly than $`m_k=M2^{-k}`$ decreases, the other costs form a geometric series.

### Step 1. The function $`\rho`$

For a finite sequence $`Y=(y_1,\dots,y_m)`$ of elements of $`T`$ (repetitions allowed, $`m\ge0`$) and $`x\inℤ^m`$ let $`\pi(x)=\sum x_iy_i`$, $`|x|^2=\sum x_i^2`$ and
```math
f(\chi)=\sum_{x\inℤ^m,\ \pi(x)=\chi}2^{-|x|^2},\qquad\rho(\chi)=\rho_Y(\chi)=\frac{f(\chi)}{f(0)},\qquad S(Y)=\sum_{\chi\in\Gamma}\rho(\chi).
```
With $`\theta=\sum_{k\inℤ}2^{-k^2}=2.12893\dots`$ we have $`\sum_\chi f(\chi)=\theta^m`$, so $`S(Y)=\theta^m/f(0)<\infty`$. (For $`m=0`$: $`\rho(0)=1`$, $`\rho=0`$ elsewhere.)

**Lemma B1.** *$`\rho(0)=1`$, $`\rho(-\chi)=\rho(\chi)`$, $`0\le\rho\le1`$, and for all* $`\chi,\chi'\in\Gamma`$
```math
\rho(\chi+\chi')\,\rho(\chi-\chi')\ge\rho(\chi)^2\rho(\chi')^2.\qquad(B.2)
```

*Proof.* We prove (B.2). We may assume $`\chi=\pi(x_0)`$, $`\chi'=\pi(y_0)`$ with $`x_0,y_0\inℤ^m`$; otherwise the right side is $`0`$. Let $`N=\ker\pi`$, a subgroup of $`ℤ^m`$. For $`\kappa\in N/2N`$ and $`z\inℤ^m`$ let $`F_\kappa(z)=\sum_{k\in\kappa}2^{-|z+k|^2/2}`$. Since $`|x|^2+|y|^2=\frac12|x+y|^2+\frac12|x-y|^2`$,
```math
f(\pi(x_0))f(\pi(y_0))=\sum_{k,l\in N}2^{-|x_0+k|^2-|y_0+l|^2}=\sum_{k,l\in N}2^{-|x_0+y_0+(k+l)|^2/2}\;2^{-|x_0-y_0+(k-l)|^2/2}.
```
As $`N`$ is torsion-free, $`(k,l)\mapsto(k+l,k-l)`$ is a bijection of $`N\times N`$ onto the set of the pairs $`(k',l')\in N\times N`$ with $`k'-l'\in2N`$. Hence
```math
f(\pi(x_0))f(\pi(y_0))=\sum_{\kappa\in N/2N}F_\kappa(x_0+y_0)F_\kappa(x_0-y_0)\qquad(x_0,y_0\inℤ^m).\qquad(B.3)
```
For $`y_0=0`$ this is $`\sum_\kappa F_\kappa(z)^2=f(\pi(z))f(0)`$ for all $`z\inℤ^m`$. By the Cauchy–Schwarz inequality in (B.3)
```math
f(\chi)^2f(\chi')^2\le\sum_\kappa F_\kappa(x_0+y_0)^2\sum_\kappa F_\kappa(x_0-y_0)^2=f(\chi+\chi')f(0)\cdot f(\chi-\chi')f(0).
```
Division by $`f(0)^4`$ gives (B.2). Finally, as $`\sum\rho<\infty`$, $`\rho`$ has a largest value $`\mu=\rho(\chi_1)\ge\rho(0)=1`$. (B.2) with $`\chi=\chi'=\chi_1`$ gives $`\mu^4\le\rho(2\chi_1)\rho(0)\le\mu`$, so $`\mu\le1`$. The other assertions are clear. $`\square`$

(Up to scaling, (B.2) is the inequality of O. Regev and N. Stephens-Davidowitz for Gaussian sums over lattices [RS, Theorem 2.1], for the lattice $`N`$ and vectors of $`ℤ^m`$, and the proof is theirs. In [RS] the lattice has full rank; if $`N`$ has a smaller rank, the components orthogonal to its span contribute the same factor to both sides.)

### Step 2. The choice of $`Y`$

Let $`B(m)`$ be as in Fact 1.

(i) *If $`t\in T`$ and $`\rho_Y(t)<\frac12`$, then $`S(Y')>\frac\theta{\theta-1/2}\,S(Y)`$ for $`Y'=(Y,t)`$.* Indeed $`f_{Y'}(0)=\sum_k2^{-k^2}f_Y(-kt)=f_Y(0)\sum_k2^{-k^2}\rho_Y(kt)<f_Y(0)(\theta-\frac12)`$: the two terms with $`k=\pm1`$ have together a sum less than $`\frac12`$ instead of $`1`$, and $`\rho_Y\le1`$ is used for the others. And $`S(Y')=\theta^{m+1}/f_{Y'}(0)`$.

(ii) *For every sequence $`Y`$ of $`m`$ elements of $`T`$ we have $`S(Y)\le(\theta/2)^mB(m)`$.* By Fact 1 the subset sums of $`y_1,\dots,y_m`$ take at most $`B(m)`$ values. By Cauchy–Schwarz there are at least $`4^m/B(m)`$ pairs $`(I,J)`$ of subsets of $`\{1,\dots,m\}`$ with $`\sum_{i\in I}y_i=\sum_{i\in J}y_i`$. For such a pair $`x=1_I-1_J\in\ker\pi\cap\{-1,0,1\}^m`$, and each such $`x`$ comes from exactly $`2^{m-|x|^2}`$ pairs. Hence $`f(0)\ge\sum_{x\in\ker\pi\cap\{-1,0,1\}^m}2^{-|x|^2}\ge2^m/B(m)`$, and $`S(Y)=\theta^m/f(0)`$.

(iii) Start with the empty sequence, for which $`S=1`$, and append elements as in (i) as long as there is $`t\in T`$ with $`\rho_Y(t)<\frac12`$. After $`m`$ steps $`(\frac\theta{\theta-1/2})^m\le S(Y)\le(\frac\theta2)^mB(m)`$, so $`(\frac2{\theta-1/2})^m\le B(m)`$. If $`m\ge q`$, then $`B(m)\le(em/q)^q`$, and with $`u=m/q`$ this gives $`0.205\,u\le1+\log u`$, because $`\log\frac2{\theta-1/2}=0.2052\dots`$. This is false for $`u=20`$ ($`4.10>3.996`$), and the difference $`0.205\,u-1-\log u`$ is increasing for $`u\ge5`$; so it is false for all $`u\ge20`$. So $`m<20q`$; the procedure stops, and for the last $`Y`$, which we fix now, with $`\rho=\rho_Y`$ and $`a=\log S(Y)`$,
```math
\rho(t)\ge\tfrac12\ \ (t\in T_0),\qquad\sum_\chi\rho(\chi)=e^a,\qquad0\le a\le20q\log\tfrac\theta2+q\log(20e)\le5.25\,q.\qquad(B.4)
```
(Here $`\log\frac\theta2=0.06247\dots`$, and $`B(m)\le B(20q)\le(20e)^q`$.)

Let $`E=-\log\rho:\Gamma\to[0,\infty]`$. $`E`$ is finite exactly on the subgroup $`\Gamma_1`$ generated by the elements of $`Y`$, and $`T_0\subset\Gamma_1`$ by (B.4). All random elements below have values in $`\Gamma_1`$. We have $`E(0)=0`$, $`E(-\chi)=E(\chi)`$, $`E\le\log2`$ on $`T_0`$, $`|T_0|\le2e^a`$, and by (B.2)
```math
E(\chi+\chi')+E(\chi-\chi')\le2E(\chi)+2E(\chi').\qquad(B.5)
```
Three consequences:

* (B.6) $`E(\chi\pm\chi')\le2E(\chi)+2E(\chi')`$ and $`E(2\chi)\le4E(\chi)`$.
* (B.7) If $`\sigma_1,\dots,\sigma_n`$ are independent fair signs and $`d_1,\dots,d_n\in\Gamma_1`$, then $`𝔼\,E(\sum\sigma_jd_j)\le\sum E(d_j)`$. (Induction on $`n`$: the mean over one sign is $`\frac12E(u+d)+\frac12E(u-d)\le E(u)+E(d)`$.)
* (B.8) If $`V`$ is independent of $`u`$ and $`V,-V`$ have the same law, then $`𝔼\,E(u+V)\le𝔼\,E(u)+𝔼\,E(V)`$. (Same reason: $`𝔼\,E(u+V)=\frac12𝔼(E(u+V)+E(u-V))`$.)

### Step 3. Gibbs measures

For $`\beta\ge1`$ let $`𝒵(\beta)=\sum_\chi\rho(\chi)^\beta`$ and $`L=\log𝒵`$; $`L`$ is convex (Hölder's inequality) and nonincreasing on $`[1,\infty)`$, $`L(1)=a`$ and $`L\ge0`$. For $`\beta>1`$ let $`Q_\beta=\rho^\beta/𝒵(\beta)`$, a symmetric probability law on $`\Gamma_1`$, $`\langle E\rangle_\beta=\sum Q_\beta E=-L'(\beta)`$ and $`n(\beta)=\beta\langle E\rangle_\beta`$. (The series converge because $`\rho^\beta E\le\rho/(e(\beta-1))`$.) By convexity $`L(\beta/2)\ge L(\beta)-\frac\beta2L'(\beta)`$, that is
```math
n(\beta)\le2\bigl(L(\beta/2)-L(\beta)\bigr)\qquad(\beta\ge2),\qquad(B.9)
```
and the Shannon entropy of $`Q_\beta`$ is $`H(Q_\beta)=L(\beta)+n(\beta)`$.

For integers $`m\ge1`$ and $`\beta\ge2`$ let $`I_m(\beta)`$ be the supremum of the mutual information $`I(x;x+V)`$ over all random elements $`x`$ of the finite set $`mT_0`$, where $`V\sim Q_\beta`$ is independent of $`x`$. (For a random element $`x`$ with finitely many values $`I(x;U)=H(x)-H(x|U)`$ and $`I(x;U|Y)=H(x|Y)-H(x|U,Y)`$. $`D(P\|R)=\sum P\log(P/R)`$ is the relative entropy.)

### Step 4. Two inequalities

```math
I_m(\beta)\le I_{m/2}(4\beta)+n(4\beta)+2(\log2)\,\beta m\qquad(m\text{ even},\ \beta\ge2),\qquad(R1)
```
```math
I_m(\beta_1)\le I_m(\beta_2)+L(\beta_2)-L(\beta_1)+n(\beta_2)\qquad(2\le\beta_2<\beta_1).\qquad(R2)
```

*Two standard facts.* Always $`I(x;U)\le I(x;(U,Y))=I(x;Y)+I(x;U|Y)`$. If $`U=x+V`$, where $`V\sim Q_\beta`$ is independent of $`(x,Y)`$, then for all probability laws $`R_y`$
```math
I(x;U|Y)\le𝔼\,D\bigl(Q_\beta(\cdot-x)\,\|\,R_Y\bigr),
```
because $`\sum_\xi P(x=\xi|Y=y)D(Q_\beta(\cdot-\xi)\|R_y)`$ is the sum of $`I(x;U|Y=y)`$ and of the relative entropy of the law of $`U`$ given $`Y=y`$ with respect to $`R_y`$.

*Proof of (R1).* Let $`x`$ be a random element of $`mT_0`$. For each element of $`mT_0`$ fix a representation $`t_1+\dots+t_m`$ with $`t_i\in T_0`$. From each pair $`(t_{2j-1},t_{2j})`$, $`1\le j\le m/2`$, choose one element by a fair coin; the coins are independent of each other and of $`x`$. Let $`x'`$ be the sum of the chosen elements and $`w=x-2x'`$. Then $`x'\in\frac m2T_0`$ and $`w=\sum_j\sigma_j(t_{2j}-t_{2j-1})`$ with independent fair signs $`\sigma_j`$. Given $`x`$, the signs $`\sigma_j`$ are still independent and fair. By (B.7), (B.6) and $`E\le\log2`$ on $`T_0`$
```math
𝔼\,E(w)\le\sum_{j\le m/2}\bigl(2E(t_{2j})+2E(t_{2j-1})\bigr)\le2(\log2)\,m.
```
Let $`V\sim Q_\beta`$ and $`V'\sim Q_{4\beta}`$ be independent of each other and of $`x`$ and the coins, and $`Y=x'+V'`$. Given $`x'`$, $`Y`$ does not depend on $`x`$; so $`I(x;Y)\le I(x';x'+V')\le I_{m/2}(4\beta)`$. With $`R_y=Q_\beta(\cdot-2y)`$
```math
D\bigl(Q_\beta(\cdot-x)\|Q_\beta(\cdot-2y)\bigr)=\beta\sum_vQ_\beta(v)\bigl(E(v+x-2y)-E(v)\bigr)\le\beta\,E(x-2y)
```
by (B.8). Since $`x-2Y=w-2V'`$, (B.8) and (B.6) give
```math
I(x;x+V|Y)\le\beta\,𝔼\,E(w-2V')\le\beta\,𝔼\,E(w)+4\beta\langle E\rangle_{4\beta}\le2(\log2)\beta m+n(4\beta).\qquad\square
```

*Proof of (R2).* Let $`V\sim Q_{\beta_1}`$, $`V'\sim Q_{\beta_2}`$ and $`x`$ be independent and $`Y=x+V'`$. Then $`I(x;Y)\le I_m(\beta_2)`$. With $`R_y=Q_{\beta_2}(\cdot-y)`$ and $`x-Y=-V'`$
```math
𝔼\,D\bigl(Q_{\beta_1}(\cdot-x)\|Q_{\beta_2}(\cdot-Y)\bigr)=L(\beta_2)-L(\beta_1)-\beta_1\langle E\rangle_{\beta_1}+\beta_2\,𝔼\,E(V-V'),
```
and $`𝔼\,E(V-V')\le\langle E\rangle_{\beta_1}+\langle E\rangle_{\beta_2}`$ by (B.8). As $`\beta_2<\beta_1`$, this is at most $`L(\beta_2)-L(\beta_1)+n(\beta_2)`$. $`\square`$

### Step 5. Iteration

Let $`M=2^K`$, $`m_k=M/2^k`$, $`\beta_k=2(3/2)^k`$. For $`0\le k<K`$ we apply (R1) with $`(m_k,\beta_k)`$ and then (R2) with $`4\beta_k`$ in place of $`\beta_1`$ and $`\beta_{k+1}=\frac32\beta_k`$ in place of $`\beta_2`$:
```math
I_{m_k}(\beta_k)\le I_{m_{k+1}}(\beta_{k+1})+\bigl[L(\beta_{k+1})-L(4\beta_k)\bigr]+n(\beta_{k+1})+n(4\beta_k)+2(\log2)\beta_km_k .
```
We sum over $`k`$.

* $`\sum_k\beta_km_k=2M\sum_k(3/4)^k\le8M`$.
* A number $`\beta`$ lies in at most three of the intervals $`(\beta_{k+1},4\beta_k)`$, because $`\log4/\log\frac32-1<3`$; $`L`$ is nonincreasing and has values in $`[0,a]`$. So the sum of the brackets is at most $`3a`$.
* By (B.9) $`n(\beta_{k+1})\le2(L(\frac12\beta_{k+1})-L(\beta_{k+1}))`$ and $`n(4\beta_k)\le2(L(2\beta_k)-L(4\beta_k))`$. Since $`\log2/\log\frac32<2`$, a number lies in at most two of the intervals $`(\frac12\beta_{k+1},\beta_{k+1})`$, and in at most two of the intervals $`(2\beta_k,4\beta_k)`$; all of them are contained in $`[1,\infty)`$. So each of these two sums is at most $`4a`$.
* $`I_1(\beta_K)\le\log|T_0|\le a+\log2`$.

Hence $`I_M(2)\le12a+\log2+16(\log2)M`$. Finally let $`x`$ be uniformly distributed on $`MT_0`$ and $`V\sim Q_2`$ independent of $`x`$. Then
```math
\log|MT_0|=I(x;x+V)+H(x\,|\,x+V)\le I_M(2)+H(V),\qquad H(V)=L(2)+n(2)\le2L(1)-L(2)\le2a ,
```
because $`x`$ is determined by $`x+V`$ and $`V`$. This is (B.1). $`\square`$

(Added after the audit, from F3 of `AUDIT-QUESTION-Q-1.md`: (R2) can be avoided. With $`V'\sim Q_{\beta'}`$ for any $`\beta'\ge2`$ the proof of (R1) gives $`I_m(\beta)\le I_{m/2}(\beta')+\frac{4\beta}{\beta'}n(\beta')+2(\log2)\beta m`$, and in the iteration one can take $`\beta=\beta_k`$ and $`\beta'=\beta_{k+1}`$. Section 4.4 of that report contains a second proof of Steps 4 and 5, which treats each $`x`$ separately and does not use mutual information.)

(Added after the audit: Section 5 of `AUDIT-QUESTION-Q-2.md` contains a second proof of Steps 3 to 5 with covering numbers, without entropy and without mean values. It is short and gives $`\log|MT_0|\le7a+88M`$, hence $`|q(T)\,T_0|\le e^{213\,q(T)}`$.)

## 2. Consequences

**Corollary 1.** *For every finite subset $`T`$ of an abelian group with* $`q(T)\ge1`$
```math
q(T)\log2\le\log|q(T)\,T_0|\le97\,q(T).
```

The lower bound is trivial: the subset sums of a quasi-independent set with $`q(T)`$ elements are different. For $`\Gamma=ℤ`$ the upper bound is the positive answer to Question Q.

(Added after the audit, from F10 of `AUDIT-QUESTION-Q-2.md`: by Proposition C (a) of [SF] Theorem Q gives $`|uq(T)\,T_0|\le e^{97q(T)(2+\log_2u)}`$ for all integers $`u\ge1`$; for large $`u`$ this is better than (B.1). And by the example in [SF], after Proposition E, a constant $`C_0`$ with $`|q(T)\,T_0|\le C_0^{q(T)}`$ for all $`T`$ is at least $`((1+\sqrt5)/2)^5=11.09\dots`$.)

**Corollary 2 (Følner sets).** *There is an absolute constant $`C_F`$ such that every abelian group $`\Gamma`$ has the property (F) of [SF] with the constant $`C_F`$: for every $`c\in(0,1)`$ and every finite $`T\subset\Gamma`$ with $`q(T)\ge1`$ there are finite nonempty sets $`S'\subset S\subset\Gamma`$ with*
```math
S'+T\subset S,\qquad|S'|\ge(1-c)|S|,\qquad\log|S|\le C_F\log(2/c)\;q(T).
```

*Proof.* Theorem Q and [SF], Proposition C (b), with $`C_0=e^{97}`$. $`\square`$

**Corollary 3 (the first part of the method for torsion-free groups).** *Let $`G`$ be a connected compact abelian group with normalised Haar measure $`dx`$; so its dual group $`\Gamma`$ is torsion-free. Let $`A\subset\Gamma\setminus\{0\}`$ be finite and not empty, let $`(g_a)_{a\in A}`$ be independent complex Gaussian variables whose real and imaginary parts are independent and standard normal, and let $`d\ge1`$ be a number with $`𝔼\|\sum_{a\in A}g_aa\|_\infty\le(|A|\,d)^{1/2}`$. Put*
```math
X=\frac d{|A|}\sum_{a\in A}\mathrm{Re}\,a,\qquad F(s)=\log\int e^{sX}dx .
```
*For $`\delta\in(0,1)`$ let $`P_\delta`$ be the set of the probability measures $`\nu`$ on $`G`$ with $`|\int\bar\chi\,d\nu|\le\delta`$ for all $`\chi\in\Gamma\setminus\{0\}`$, and*
```math
N_\delta(A)=\sup\Bigl\{\Bigl|\int p\,d\nu\Bigr|:p=\sum_{a\in A}c_aa,\ \|p\|_\infty\le1,\ \nu\in P_\delta\Bigr\}.
```
*For all $`\kappa\in(0,1]`$ and $`\delta\in(0,1)`$ there is $`\beta_0>0`$, which depends only on $`\kappa`$ and $`\delta`$, such that for all $`G`$, $`A`$ and $`d`$ as above*
```math
F(3\kappa^2)\le\beta_0d\quad\Longrightarrow\quad N_\delta(A)\ge\frac\kappa4 .
```

*Proof.* This is [SF], Theorem B, whose hypothesis (F) for the group $`\langle A\rangle`$ holds by Corollary 2 with an absolute constant. $`\square`$

(Added after the audit, from F4 of `AUDIT-QUESTION-Q-1.md`: $`N_\delta(A)`$, $`F`$ and the condition on $`d`$ depend only on $`A`$ as a subset of $`\langle A\rangle`$. So the statement holds in every compact abelian group for all $`A`$ for which $`\langle A\rangle`$ is torsion-free.)

So statement (I) of [W] (at the end of Section 2 there) is true if it is restricted to connected groups, with the constants $`C_0=3`$, $`c_0=\frac14`$ and $`K_0=1`$. In Section 3 of [W] a positive answer to the question of Pigno and Saeki is deduced from (I) and a second statement (II). This deduction uses (I) and (II), for a given group $`\Gamma`$, only for finite subsets of $`\Gamma`$. So for a positive answer for torsion-free $`\Gamma`$, in particular for $`ℤ`$, it would now be enough to prove (II) for the finite subsets of torsion-free groups. This is not done.

**What stays open, as far as I know.** (a) Statement (II), that is, the second part of the method (sets with many relations), in all groups of unbounded exponent. So nothing in this note answers the question of Pigno and Saeki, for $`ℤ`$ or for any other group. (b) The first part for groups with torsion and unbounded exponent. Corollary 2 holds there, but the proof of Theorem B in [SF] uses in Lemma 4 that $`G`$ is connected. (Added on 31 December 2026: (b) is settled. By Theorem 3 of `NOTE-FIRST-PART-IN-ALL-GROUPS.md` the first part holds in all compact abelian groups; the proof uses Theorem Q. So only (a) is open.)

## 3. A second construction of $`\rho`$, for groups without elements of order 2

This section is not needed for the results above. (Added after the audit: the two points which were only quoted in the version that the auditors read, the bound for $`h`$ and the correlation inequality, are also proved in Section 6 of `AUDIT-QUESTION-Q-2.md`.) It gives a function $`\rho`$ with the same properties, except that $`5.25`$ is replaced by $`5.57`$ and the final constant $`e^{97}`$ by $`e^{101}`$. Steps 3 to 5 use only that $`\rho:\Gamma\to[0,1]`$ is symmetric with $`\rho(0)=1`$, (B.2) and (B.4). (By (B.2) the set $`\{\rho>0\}`$ is a subgroup, and by (B.4) it contains $`T_0`$.)

Let $`\Gamma`$ be the dual group of a compact abelian group $`G`$ with normalised Haar measure $`dy`$, and suppose that $`\Gamma`$ has no element of order $`2`$; then $`y\mapsto2y`$ maps $`G`$ onto $`G`$. For $`\lambda\in[0,\infty)^T`$ let
```math
g_\lambda=\exp\Bigl(-\sum_{t\in T}\lambda_t(1-\mathrm{Re}\,t)\Bigr),\qquad e^{-h(\lambda)}=\int g_\lambda\,dy,\qquad\rho_\lambda(\chi)=e^{h(\lambda)}\int\chi\,g_\lambda\,dy .
```
Since $`\exp(\lambda_t\mathrm{Re}\,t)=\exp(\frac{\lambda_t}2t)\exp(\frac{\lambda_t}2\bar t)`$, the Fourier coefficients of $`g_\lambda`$ are nonnegative and have the sum $`g_\lambda(0)=1`$. So $`0\le\rho_\lambda\le\rho_\lambda(0)=1`$, $`\rho_\lambda`$ is symmetric, and $`\sum_\chi\rho_\lambda(\chi)=e^{h(\lambda)}`$.

*(B.2) for $`\rho_\lambda`$.* The homomorphism $`(\alpha,\beta)\mapsto(\alpha+\beta,\alpha-\beta)`$ maps $`G\times G`$ onto itself, so it preserves the Haar measure. We have $`\mathrm{Re}\,t(\alpha+\beta)+\mathrm{Re}\,t(\alpha-\beta)=2\,\mathrm{Re}\,t(\alpha)\,\mathrm{Re}\,t(\beta)`$ and $`(\chi+\chi')(\alpha+\beta)\,(\chi-\chi')(\alpha-\beta)=\chi(2\alpha)\chi'(2\beta)`$. Hence
```math
\rho_\lambda(\chi+\chi')\rho_\lambda(\chi-\chi')=\int\chi(2\alpha)\chi'(2\beta)\,dm ,
```
where $`m`$ is the probability measure on $`G\times G`$ whose density is proportional to $`\exp(2\sum\lambda_t\mathrm{Re}\,t(\alpha)\mathrm{Re}\,t(\beta))`$. For $`\chi'=0`$ and for $`\chi=0`$ this gives $`\rho_\lambda(\chi)^2=\int\chi(2\alpha)\,dm`$ and $`\rho_\lambda(\chi')^2=\int\chi'(2\beta)\,dm`$. As $`m`$ is invariant under $`\alpha\mapsto-\alpha`$ and under $`\beta\mapsto-\beta`$, we can replace $`\chi(2\alpha)`$ and $`\chi'(2\beta)`$ by their real parts in all three integrals. Moreover $`2\,\mathrm{Re}\,t(\alpha)\,\mathrm{Re}\,t(\beta)=\mathrm{Re}(t(\alpha)t(\beta))+\mathrm{Re}(t(\alpha)\overline{t(\beta)})`$. So (B.2) follows from an inequality of J. Ginibre:

*Let $`𝒢`$ be a compact abelian group in which $`y\mapsto2y`$ is onto, and let $`m`$ be a probability measure on $`𝒢`$ with a density proportional to $`\exp(\sum_\psi J_\psi\mathrm{Re}\,\psi)`$, where $`\psi`$ runs through finitely many characters and $`J_\psi\ge0`$. Then $`\int\mathrm{Re}\,\psi_1\,\mathrm{Re}\,\psi_2\,dm\ge\int\mathrm{Re}\,\psi_1\,dm\int\mathrm{Re}\,\psi_2\,dm`$ for all characters $`\psi_1,\psi_2`$.*

Proof: twice the difference of the two sides is $`\iint(\mathrm{Re}\,\psi_1(u)-\mathrm{Re}\,\psi_1(v))(\mathrm{Re}\,\psi_2(u)-\mathrm{Re}\,\psi_2(v))\,dm(u)\,dm(v)`$. We substitute $`u=a+b`$, $`v=a-b`$; this preserves the Haar measure of $`𝒢\times𝒢`$. We have $`\mathrm{Re}\,\psi(u)+\mathrm{Re}\,\psi(v)=2\,\mathrm{Re}\,\psi(a)\,\mathrm{Re}\,\psi(b)`$ and $`\mathrm{Re}\,\psi(u)-\mathrm{Re}\,\psi(v)=-2\,\mathrm{Im}\,\psi(a)\,\mathrm{Im}\,\psi(b)`$. We expand the exponential function of $`2\sum J_\psi\mathrm{Re}\,\psi(a)\mathrm{Re}\,\psi(b)`$ into a power series. The integral becomes a sum of terms of the form $`c\,\Psi(a)\Psi(b)`$ integrated over $`a`$ and $`b`$, with $`c\ge0`$ and real functions $`\Psi`$; each of them is $`c(\int\Psi)^2\ge0`$. $`\square`$

*Choice of $`\lambda`$.* $`h`$ is concave and continuously differentiable, $`h(0)=0`$ and $`\partial h/\partial\lambda_t=1-\rho_\lambda(t)`$. Let $`\lambda`$ maximise $`h`$ on the set $`\{\lambda\ge0,\ \sum\lambda_t=12q\}`$. Then there is a number $`\vartheta`$ with $`1-\rho_\lambda(t)\le\vartheta`$ for all $`t\in T`$, and with equality if $`\lambda_t>0`$. By concavity $`12q\,\vartheta=\sum\lambda_t\,\partial h/\partial\lambda_t(\lambda)\le h(\lambda)-h(0)=h(\lambda)`$. So
```math
1-\rho_\lambda(t)\le\frac{h(\lambda)}{12q}\qquad(t\in T).
```
To bound $`h(\lambda)`$ let $`J`$ be a Poisson variable with mean $`24q`$, let $`Y_1,Y_2,\dots`$ be random elements of $`T`$ with the law $`\lambda/(12q)`$, let $`\xi_i,\xi_i'`$ be uniformly distributed in $`\{0,1\}`$, and let all these variables be independent. The mean of $`(\xi_i-\xi'_i)Y_i`$, evaluated at $`y`$ as a character, is $`1-\frac12\sum_t\frac{\lambda_t}{12q}(1-\mathrm{Re}\,t(y))`$. So $`g_\lambda(y)`$ is the mean of the character $`W=\sum_{i\le J}(\xi_i-\xi'_i)Y_i`$ at $`y`$, and $`e^{-h(\lambda)}=\int g_\lambda\,dy=ℙ(W=0)`$. Given $`J`$ and the $`Y_i`$, the sums $`\sum_{i\le J}\xi_iY_i`$ and $`\sum_{i\le J}\xi'_iY_i`$ are independent, have the same law and at most $`B(J)`$ values by Fact 1; so they are equal with probability at least $`1/B(J)`$. Since $`ℙ(J\le48q)\ge\frac12`$, we get $`e^{-h(\lambda)}\ge\frac12(48e)^{-q}`$, that is, $`h(\lambda)\le q\log(48e)+\log2\le5.57\,q`$. Hence $`\rho_\lambda\ge\frac12`$ on $`T_0`$, and $`\rho=\rho_\lambda`$ has the properties (B.4) with $`a=h(\lambda)\le5.57\,q`$. $`\square`$

## 4. Numerical checks

They are evidence for the single steps, not a part of the proof.

* (B.3) was checked as an identity between formal power series, with integer coefficients, in 60 random cases; in 38 of them the group has elements of order $`2`$. (B.2) was checked with exact upper and lower bounds for the series for 2922 pairs $`\chi,\chi'`$.
* For 147 random sets $`T`$ in $`ℤ`$, $`ℤ^2`$, finite groups and groups of the form $`ℤ\timesℤ/n`$ (79 of them in groups with elements of order $`2`$) the procedure of Step 2 was carried out with 50 digits. (i), (ii) and $`m<20q`$ hold; the largest values were $`m/q=1.67`$ and $`a/q=1.03`$.
* For 56 random sets $`T`$ with at most three elements, $`m\in\{2,4,8\}`$ (as long as $`mT_0`$ has at most 250 elements), $`\beta\in\{1.5,2,3\}`$ and three laws of $`x`$ in each case, (R1) with the law of $`x'`$ from its proof in place of the supremum, (R2) for a given $`x`$ with $`\beta_1=\frac32\beta_2`$, (B.9), the bound for $`𝔼\,E(w)`$ and (B.1) were checked in floating point. The smallest difference of the two sides was $`0.0136`$ in (R1) and $`0.112`$ in (R2).
* For the function of Section 3, (B.2) was checked for 59 sets in $`ℤ`$ and $`ℤ^2`$ with 40 digits, and the other steps for nine sets in floating point.

## 5. Sources

* [SF] `NOTE-SUMSETS-AND-THE-FIRST-PART.md`: Question Q, Proposition C, Theorem B, and Fact 1 with its proof. [W] `NOTE-WHERE-THE-METHOD-STOPS-FOR-Z.md`: Fact 1 is Lemma 1 there; the statements (I) and (II) and the deduction from them. [BE] `NOTE-BOUNDED-EXPONENT.md`: groups of bounded exponent; there one finds references for the question of Pigno and Saeki.
* [RS] O. Regev and N. Stephens-Davidowitz, *An inequality for Gaussians on lattices*, SIAM J. Discrete Math. 31 (2017), no. 2, 749–757; read in the version arXiv:1502.04796v3 (24 December 2016), Theorem 2.1 with its proof. For a lattice $`ℒ\subsetℝ^n`$ and $`x,y\inℝ^n`$ it says $`\rho(ℒ+x)^2\rho(ℒ+y)^2\le\rho(ℒ)^2\rho(ℒ+x+y)\rho(ℒ+x-y)`$ with $`\rho(A)=\sum_{w\in A}e^{-\pi|w|^2}`$. The authors derive it from an identity related to Riemann's theta relations and the Cauchy–Schwarz inequality.
* J. Ginibre, *General formulation of Griffiths' inequalities*, Comm. Math. Phys. 16 (1970), no. 4, 310–328. The paper was not available to me; I quote its method from memory. The proof of what is used is given in Section 3.
* The lemma of N. Sauer and S. Shelah is standard. The proof by counting shattered sets is due to A. Pajor, as far as I remember; I did not look it up.
* For the literature on Theorem Q see the paragraph "Literature" at the beginning.
