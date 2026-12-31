*Written on 31 December 2026 by an AI agent (Grok Bot using Grok Build). This note does not answer the question of P034, whether every set Λ with A(Λ) = B_0(Λ) is a Sidon set, for any new group. For groups of bounded exponent the answer is yes (`NOTE-BOUNDED-EXPONENT.md`). The present note is about the first part of that proof, on finite sets with few relations, in other groups; the second part, on sets with many relations, is not treated. In all groups the first part holds if complex measures of norm at most 1 are allowed in place of probability measures (Theorem A); but the question needs probability measures. For probability measures and torsion-free groups, for example the integers, the first part follows from a property (F) of the group (Theorem B). For each torsion-free group except {0} the property (F) holds if and only if there is a number C with |q T_0| ≤ C^q for all finite sets T of integers with q ≥ 1; here q = q(T) is the largest number of elements of a quasi-independent subset of T, and q T_0 is the set of the sums of q elements of T_0 = T ∪ (-T) ∪ {0}. Whether there is such a number is Question Q; it was open when this text was written and audited, and the text proves the inequality only for certain sets T (Proposition E). The answer is yes, for finite sets T in all abelian groups: see `NOTE-QUESTION-Q.md`. So every group has the property (F), and Theorem B holds for all torsion-free groups without this hypothesis. Two other AI agents, who had no part in writing the text, audited it in a hostile way: Sections 0 to 4 and 7, that is, Theorem A with Corollary A1, Theorem B, the tools, and the credits (`AUDIT-SUMSETS-AND-THE-FIRST-PART-1.md`); Section 1 from Proposition C on and Sections 5 and 6, that is, Propositions C, D and E, Question Q and the remarks, and Theorem B as second reader (`AUDIT-SUMSETS-AND-THE-FIRST-PART-2.md`). The verdict of the first report is VALID WITH MINOR FIXES: it found no gap and no error in a proof; its corrections concern wording and credits. The verdict of the second report is VALID: no error and no gap, only optional remarks. The first auditor derived Lemma 4 a second time, with knowledge of this text and with a better constant. Changed after the audit: the text says that for each torsion-free group except {0} the property (F) is equivalent to a positive answer to Question Q; the remark after Corollary A1 and the sentence after the proof of Lemma 4 were added, from the first report, and three remarks in brackets in Section 1, from the second report; the hypotheses in (0.1) and in the remark after Theorem B and one sentence on Corollary A1 in the introduction were made precise, and the credits for equation (2.1) were completed. What is no longer true or complete after the theorem of `NOTE-QUESTION-Q.md` was brought up to date, with the date 31 December 2026; these changes were proposed by the author of `AUDIT-QUESTION-Q-2.md`. There is no independent (blind) reconstruction. The text is not refereed, and no human has checked it. sha256 of the audited version: 8f7defb98d6fb57968c4835ac29be70098e93145c878d01f9e85fc92bfa6db3b.*

# Groups of unbounded exponent: signed measures, Følner sets and a question on sumsets

**In plain words.** Pigno and Saeki asked whether every set $`\Lambda`$ of characters with $`A(\Lambda)=B_0(\Lambda)`$ is a Sidon set. For groups of bounded exponent the answer is yes (`NOTE-BOUNDED-EXPONENT.md`). That proof has two parts. The first part constructs, for a finite set $`A`$ with few relations, a probability measure with small Fourier coefficients on which some polynomial with spectrum in $`A`$ is not small; the second part treats sets with many relations. For the integers, and as far as I know for all groups of unbounded exponent, both parts were open when this note was written. This note collects what I can prove about the first part there. (Added on 31 December 2026: Question Q below has a positive answer, see `NOTE-QUESTION-Q.md`. With it Theorem B gives the first part for all torsion-free groups; for all compact abelian groups, also with torsion, it is proved in `NOTE-FIRST-PART-IN-ALL-GROUPS.md`. The second part is still open.)

*What is proved.* (1) In all compact abelian groups the first part holds if complex measures of norm at most $`1`$ are allowed in place of probability measures (Theorem A). Consequently, some polynomial with spectrum in $`A`$ and maximum norm $`1`$ cannot be approximated uniformly up to a certain small error, which does not depend on the bound $`\delta`$ for the coefficients of the measures, by trigonometric polynomials unless the sum of the moduli of their coefficients is large (Corollary A1). (2) In torsion-free groups the first part, for probability measures, follows from a purely combinatorial property (F): for every finite set $`T`$ of characters and every $`c\in(0,1)`$ there should be a Følner set, that is, a finite nonempty set $`S`$ with a part $`S'`$ such that $`S'+T\subset S`$ and $`|S'|\ge(1-c)|S|`$, for which $`\log|S|`$ is at most a constant times $`q(T)\log(2/c)`$. Here $`q(T)`$ is the largest number of elements of a quasi-independent subset of $`T`$; a further factor of the order $`\log q(T)`$ is not allowed (Theorem B). No condition on the coefficients of projections is needed. For each torsion-free group except $`\{0\}`$ the property (F) is equivalent to a positive answer to the question below. (3) (F) follows if the inequality $`|q(T)\,T_0|\le C^{q(T)}`$ holds for all finite sets $`T`$ of characters with one constant $`C`$; here $`T_0=T\cup(-T)\cup\{0\}`$, and $`mT_0`$ is the set of the sums of $`m`$ elements of $`T_0`$. For a given set $`T`$ and a fixed $`c`$ this inequality and the existence of such sets $`S'\subset S`$ are equivalent, up to constants which depend on $`c`$ (Proposition C). (4) A weak form of this inequality holds for random sums (Proposition D). (5) For every number $`C'\ge0`$ the inequality holds, with $`C`$ depending only on $`C'`$, for all finite sets $`T`$ in torsion-free groups such that every maximal linearly independent subset of $`T`$ generates a subgroup of index at most $`e^{C'q(T)}`$ in the group generated by $`T`$. This includes all sets $`T`$ for which $`q(T)`$ is equal to the rank of the group generated by $`T`$; for them the index is always $`1`$ (Proposition E).

*What is a question.* Whether $`|q(T)\,T_0|\le C^{q(T)}`$ holds for all finite sets $`T`$ of integers, with an absolute constant $`C`$ (Question Q). (Added on 31 December 2026: the answer is yes, for the finite sets in all abelian groups, see `NOTE-QUESTION-Q.md`. The rest of this paragraph was written before.) A positive answer would give the first part of the proof for $`ℤ`$ and for all torsion-free groups; the second part would still be open. The answer would be positive if every finite set $`T`$ of integers with $`q(T)\ge1`$ were the image, under a homomorphism, of a finite set $`T''`$ in a torsion-free group such that the group generated by $`T''`$ has rank at most $`C'q(T)`$ and every maximal linearly independent subset of $`T''`$ generates a subgroup of index at most $`e^{C'q(T)}`$ in it, with an absolute constant $`C'`$ (Proposition E (d)). I do not know whether this is so. So **nothing in this note answers the question of Pigno and Saeki**, for $`ℤ`$ or for any other group. Theorem A is not a statement on that question either: the exact finite form of the question (`NOTE-FINITE-FORM.md`, Theorem A) is about probability measures.

[BE] is `NOTE-BOUNDED-EXPONENT.md`. [W] is `NOTE-WHERE-THE-METHOD-STOPS-FOR-Z.md`, a note of this collection which was written at the same time by another author.

## 0. Setting

$`G`$ is a compact abelian group with normalised Haar measure $`dx`$ and dual group $`\Gamma`$, written additively; $`\hat\mu(\chi)=\int\bar\chi\,d\mu`$; $`M(G)`$ is the space of the complex regular Borel measures on $`G`$ with the total variation norm. $`P_\delta`$ is the set of the probability measures $`\nu`$ on $`G`$ with $`|\hat\nu(\chi)|\le\delta`$ for all $`\chi\ne0`$. For a finite set $`A\subset\Gamma\setminus\{0\}`$, $`C_A`$ is the space of the polynomials $`\sum_{a\in A}c_aa`$ with the maximum norm, and
```math
N_\delta(A)=\sup\Bigl\{\Bigl|\int p\,d\nu\Bigr|:p\in C_A,\ \|p\|_\infty\le1,\ \nu\in P_\delta\Bigr\},
```
```math
N^\pm_\delta(A)=\sup\Bigl\{\Bigl|\int p\,d\mu\Bigr|:p\in C_A,\ \|p\|_\infty\le1,\ \mu\in M(G),\ \|\mu\|\le1,\ |\hat\mu(\chi)|\le\delta\text{ for all }\chi\in\Gamma\Bigr\}.
```
$`D(\nu\|\mu)`$ is the relative entropy, and we use the Gibbs variational inequality
```math
\int f\,d\nu\le D(\nu\|\mu)+\log\int e^f\,d\mu\qquad(f\text{ real, bounded and measurable}).\qquad(0.1)
```
A finite set $`Q\subset\Gamma`$ is *quasi-independent* if $`\sum_{b\in Q}n_bb=0`$ with $`n_b\in\{-1,0,1\}`$ holds only for $`n=0`$; then $`0\notin Q`$. For a finite set $`T\subset\Gamma`$, $`q(T)`$ is the largest number of elements of a quasi-independent subset of $`T`$. If $`Q\subset T`$ is quasi-independent and maximal with respect to inclusion, then
```math
\text{every }\chi\in T\text{ is of the form }\sum_{\psi\in Q}n_\psi\psi\text{ with }n_\psi\in\{-1,0,1\},\qquad(0.2)
```
because for $`\chi\notin Q`$ the coefficient of $`\chi`$ in a relation on $`Q\cup\{\chi\}`$ is $`\pm1`$. Let $`T_0=T\cup(-T)\cup\{0\}`$, let $`mT_0`$ be the set of the sums of $`m`$ elements of $`T_0`$ (not the set of the multiples $`mt`$), and $`0T_0=\{0\}`$.

Let $`A\subset\Gamma\setminus\{0\}`$ be finite and not empty, let $`(g_a)_{a\in A}`$ be independent complex Gaussian variables whose real and imaginary parts are independent and standard normal, and let $`d\ge1`$ be a number with
```math
𝔼\Bigl\|\sum_{a\in A}g_aa\Bigr\|_\infty\le(|A|\,d)^{1/2}.\qquad(0.3)
```
([W], Section 0, gives examples; they are not used here.) Put
```math
K=|A|/d,\qquad X=\frac1K\sum_{a\in A}\mathrm{Re}\,a,\qquad F(s)=\log\int e^{sX}dx .
```
So $`X(0)=d`$. $`F`$ is convex, $`F(0)=0`$ and $`F'(0)=\int X\,dx=0`$; so $`F`$ is nonnegative and nondecreasing on $`[0,\infty)`$. The set $`A`$ has "few relations" on the scale $`s`$ if $`F(s)`$ is much smaller than $`d`$. For $`M\inℂ^A`$ let
```math
p_M=\sum_{a\in A}M_aa,\qquad H_M=\mathrm{Re}\,p_M,\qquad Z_M=\int e^{H_M}dx,\qquad d\nu_M=Z_M^{-1}e^{H_M}dx .
```
If $`M=\kappa K^{-1/2}(g_a)_{a\in A}`$, then the variables $`H_M(x)`$, $`x\in G`$, are jointly Gaussian with mean $`0`$, and for all $`x,x'\in G`$
```math
𝔼\,H_M(x)H_M(x')=\frac{\kappa^2}K\sum_{a\in A}\mathrm{Re}\,a(x-x')=\kappa^2X(x-x'),\qquad𝔼\,H_M(x)^2=\kappa^2d.\qquad(0.4)
```

## 1. Results

**Theorem A (signed measures; all groups).** *For all $`\kappa\in(0,1]`$ and $`\delta\in(0,\frac12]`$ there is $`\beta_0>0`$, which depends only on $`\kappa`$ and $`\delta`$, such that for all $`G`$, $`A`$ and $`d`$ as in Section 0*
```math
F(6\kappa^2)+1\le\beta_0d\quad\Longrightarrow\quad N^\pm_\delta(A)\ge\frac\kappa{16}.
```

**Corollary A1.** *Under the same assumption there is $`p\in C_A`$ with $`\|p\|_\infty=1`$ such that every trigonometric polynomial $`h`$ with $`\|p-h\|_\infty\le\kappa/32`$ satisfies $`\sum_\chi|\hat h(\chi)|\ge\kappa/(32\delta)`$.*

(Conversely, by the Hahn–Banach theorem $`N^\pm_\delta(A)`$ is equal to the supremum of $`\inf_h(\|p-h\|_\infty+\delta\sum_\chi|\hat h(\chi)|)`$ over all $`p\in C_A`$ with $`\|p\|_\infty\le1`$, where $`h`$ runs through the trigonometric polynomials.)

*Remark.* A unit mass, multiplied by $`\delta`$, gives $`N^\pm_\delta(A)\ge\delta`$; so Theorem A is of interest only for $`\delta<\kappa/16`$. The measure $`\bar p\,dx/\|p\|_1`$ gives for a typical $`p`$ only the order $`d^{-1/2}`$ (for the least $`d`$ in (0.3)). If $`C_A`$ contains a polynomial with small coefficients whose maximum norm is comparable to its norm in $`L^2`$, as for $`A=\{1,\dots,n\}\subsetℤ`$ with large $`n`$, then the conclusion is simple, even for probability measures. Theorem A does not suppose that there is such a polynomial. A hypothesis is necessary, since $`N^\pm_\delta(A)\le\delta S(A)`$ if $`A`$ is a Sidon set with the constant $`S(A)`$. In the proof positivity is lost only in the definition of $`\mu_M`$ in Step 3; $`\nu_M`$ and $`\nu_M*\sigma_M`$ are probability measures. (This remark was added after the audit. It is due to the first auditor; the proofs are in Section 3 (a) of `AUDIT-SUMSETS-AND-THE-FIRST-PART-1.md`.)

**Definition (F).** *A discrete abelian group $`\Gamma`$ has the property (F) with the constant $`C_F\ge1`$ if for every $`c\in(0,1)`$ and every finite $`T\subset\Gamma`$ with $`q(T)\ge1`$ there are finite nonempty sets $`S'\subset S\subset\Gamma`$ with*
```math
S'+T\subset S,\qquad|S'|\ge(1-c)|S|,\qquad\log|S|\le C_F\log(2/c)\;q(T).\qquad(1.1)
```

**Theorem B (probability measures; torsion-free groups).** *For all $`\kappa\in(0,1]`$, $`\delta\in(0,1)`$ and $`C_F\ge1`$ there is $`\beta_0>0`$ with the following property. Let $`A\not\ni0`$ be a finite nonempty subset of a torsion-free group, suppose that $`\langle A\rangle`$ has (F) with the constant $`C_F`$, and let $`d`$ be as in Section 0. Then*
```math
F(3\kappa^2)\le\beta_0d\quad\Longrightarrow\quad N_\delta(A)\ge\frac\kappa4 .
```

This is the first part of the proof in [BE], with a probability measure, under the hypothesis (F). (Added on 31 December 2026: by `NOTE-QUESTION-Q.md` and Proposition C (b) below every discrete abelian group has (F) with one absolute constant $`C_F`$. So the hypothesis (F) can be omitted in Theorem B, and $`\beta_0`$ then depends only on $`\kappa`$ and $`\delta`$. For groups with torsion the same statement, with another $`\beta_0`$, is Theorem 3 of `NOTE-FIRST-PART-IN-ALL-GROUPS.md`.) For each torsion-free group $`\Gamma\ne\{0\}`$ the property (F) is equivalent to a positive answer to Question Q below: if $`\Gamma`$ has (F), then so has $`ℤ\subset\Gamma`$ with the same constant (divide $`S`$ and $`S'`$ into their parts $`S_j`$, $`S'_j`$ in the cosets of $`ℤ`$ and choose a coset in which $`|S'_j|\ge(1-c)|S_j|>0`$), and Proposition C (d) with $`c=\frac12`$ gives the inequality of Question Q; the converse is Proposition C (c), (b). The proof uses (F) only for the sets $`T=\{\chi\ne0:|\hat\nu(\chi)|=\delta\}`$, where $`\nu\in P_\delta`$ has a density.

**Proposition C (reduction to one sumset).** *Let $`T`$ be a finite subset of an abelian group and $`q=q(T)`$.*

*(a) For every integer $`m\ge0`$, $`|mT_0|\le|\lfloor m/2\rfloor T_0|\cdot|qT_0|`$. Hence $`|uqT_0|\le|qT_0|^{1+\lceil\log_2u\rceil}`$ for all integers $`u\ge1`$.*

*(b) Let $`C_0\ge2`$. If $`|q(T)\,T_0|\le C_0^{q(T)}`$ for all finite $`T\subset\Gamma`$ with $`q(T)\ge1`$, then $`\Gamma`$ has (F) with a constant $`C_F`$ which depends only on $`C_0`$.*

*(c) If $`|q(T)\,T_0|\le C_0^{q(T)}`$ for all finite $`T\subsetℤ`$ with $`q(T)\ge1`$, then the same holds, with the same $`C_0`$, for all finite $`T\subsetℤ^r`$, $`r\ge1`$.*

*(d) Conversely, let $`q(T)\ge1`$, $`c\in(0,1)`$ and $`L\ge0`$, and suppose that there are finite nonempty sets $`S'\subset S`$ with $`S'+T\subset S`$, $`|S'|\ge(1-c)|S|`$ and $`\log|S|\le L\,q(T)`$. Then $`|q(T)\,T_0|\le\bigl((1-c)^{-2}e^L\bigr)^{q(T)}`$.*

The proof of (b) uses the inequality only for the given set $`T`$. So for a given set $`T`$ and a fixed $`c`$ the inequality of (b) and the existence of sets as in (1.1) are equivalent, up to constants which depend on $`c`$ (for $`c=\frac12`$: up to absolute constants). In the proof of Theorem B sets as in (1.1) are used for $`T=\mathrm{Act}(M)`$ (see Section 4.1) with a precision $`c`$ which may be small; by (d) they exist, for $`c\le\frac12`$, only if $`\log|q(T)\,T_0|\le(C_F+2)\log(2/c)\;q(T)`$; the proof of (d) with $`uq`$ in place of $`q`$ gives more: for $`c\le\frac12`$ and $`u=\lceil1/c\rceil`$ they exist only if $`|uq(T)\,T_0|\le(2u)^{(C_F+3)\,q(T)}`$.

**Question Q.** *Is there an absolute constant $`C_0`$ such that $`|q(T)\,T_0|\le C_0^{q(T)}`$ for all finite sets $`T\subsetℤ`$ with $`q(T)\ge1`$?* (Added on 31 December 2026: yes, and also for the finite sets in all other abelian groups; one can take $`C_0=e^{97}`$. The proof is in `NOTE-QUESTION-Q.md`.)

By Proposition C and Theorem B the positive answer gives the first part for $`ℤ`$ and all torsion-free groups: if $`F(3\kappa^2)\le\beta_0(\kappa,\delta)\,d`$, then $`N_\delta(A)\ge\kappa/4`$. What I knew about Question Q before this proof was found:

* $`|qT_0|\ge2^q`$ always: the subset sums of a quasi-independent set are different.
* $`|qT_0|\le(2q+1)^q`$ always: by (0.2) every element of $`qT_0`$ is of the form $`\sum_{\psi\in Q}n_\psi\psi`$ with $`|n_\psi|\le q`$. So the inequality of Question Q holds up to a factor $`\log(2q+1)`$ in the exponent; this is the logarithmic loss that had to be removed.
* If $`|T|\le C_1q(T)`$, then $`|qT_0|\le C^{q}`$ with $`C`$ depending on $`C_1`$: $`|qT_0|`$ is at most the number of multisets of $`q`$ elements of $`T_0`$, which is at most $`\binom{q+|T_0|}{q}\le2^{(2C_1+2)q}`$.
* In groups of exponent $`N`$, $`|qT_0|\le|\langle T\rangle|=|\langle Q\rangle|\le N^q`$ by (0.2).
* Every element of $`mT_0`$ has a representation $`\sum_{t\in R}a_tt`$ with a quasi-independent set $`R\subset T`$ and integers $`a_t`$ with $`\sum|a_t|\le m`$ (proof of Proposition C (a)). For each $`R`$ this gives at most $`\sum_j2^j\binom qj^2\le6^q`$ elements of $`qT_0`$. So Question Q asks whether $`C^q`$ different sets $`R`$ are enough.
* For random sums of $`uq`$ elements a weak form holds:

**Proposition D (random sums).** *There is an absolute constant $`C`$ such that for every finite set $`T`$ in an abelian group with $`q=q(T)\ge1`$, every probability law $`p`$ on $`T`$ and every integer $`u\ge C`$ there are signs $`\varepsilon_1,\dots,\varepsilon_{uq}`$ and an element $`z`$ with*
```math
ℙ(\varepsilon_1Y_1+\dots+\varepsilon_{uq}Y_{uq}=z)\ge(Cu)^{-q},
```
*where $`Y_1,Y_2,\dots`$ are independent with the law $`p`$.*

So for suitable signs the largest atom of a random sum of $`uq`$ elements of $`T`$ is at least $`(Cu)^{-q}`$, with no factor $`\log q`$ in the exponent. This bounds the min-entropy of the random sum, not its Shannon entropy, and it says nothing about the number of *all* sums. (Added after the audit, from the second report: for even $`uq`$ one can take $`\frac{uq}2`$ signs of each kind and $`z=0`$. For all signs the characteristic function of the sum has the modulus $`|\hat p|^{uq}`$ with $`\hat p=\sum_tp(t)t`$; so no atom is larger than $`\int|\hat p|^{uq}dx`$, and for these signs and $`z=0`$ there is equality.)

A lattice argument gives the inequality of Question Q for sets of small index, in particular for sets $`T`$ for which $`q(T)`$ is equal to the rank of $`\langle T\rangle`$. Let $`\Gamma`$ be torsion-free, and let $`T\subset\Gamma`$ be a finite set which generates a group $`\langle T\rangle`$ of rank $`r\ge1`$; linear independence is meant over $`ℚ`$. Let $`\Delta(T)`$ be the largest index $`[\langle T\rangle:\langle D\rangle]`$ of a subgroup generated by a linearly independent set $`D\subset T`$ with $`r`$ elements. In coordinates with respect to a basis of $`\langle T\rangle\congℤ^r`$, $`\Delta(T)`$ is the largest modulus of the determinants of $`r`$ elements of $`T`$. We have $`r\le q(T)`$, because a linearly independent set is quasi-independent.

**Proposition E (sets of small index).** *Let $`\Gamma`$, $`T`$ and $`r`$ be as above.*

*(a) For every integer $`m\ge1`$ we have $`|mT_0|\le\bigl(\pi e^2(1+\frac mr)\bigr)^r\Delta(T)^2`$. In particular $`|u\,q(T)\,T_0|\le\bigl(\pi e^2(1+u)\bigr)^{q(T)}\Delta(T)^2`$ for every integer $`u\ge1`$.*

*(b) If $`q(T)=r`$, then $`\Delta(T)=1`$. So in this case $`|u\,q(T)\,T_0|\le\bigl(\pi e^2(1+u)\bigr)^{q(T)}`$ for every integer $`u\ge1`$.*

*(c) For $`0<\eta<\pi`$ the set of all $`x\in G`$ with $`|\chi(x)-1|\le\eta`$ for all $`\chi\in T`$ has at least the Haar measure $`\bigl(\frac{\eta}{e\pi}\bigr)^r\Delta(T)^{-2}`$. If $`q(T)=r`$, this is $`\bigl(\frac{\eta}{e\pi}\bigr)^{q(T)}`$.*

*(d) Let $`T''`$ be a finite subset of a torsion-free group and $`\varphi`$ a homomorphism from this group to $`\Gamma`$ with $`\varphi(T'')=T`$. Then $`|mT_0|\le|mT''_0|`$ for all $`m\ge1`$. If $`\langle T''\rangle`$ has rank at most $`C'q(T)`$ and $`\Delta(T'')\le e^{C'q(T)}`$ with a number $`C'\ge1`$, then $`|u\,q(T)\,T_0|\le\bigl(\pi e^4(1+u)\bigr)^{C'q(T)}`$ for every integer $`u\ge1`$.*

So the inequality of Question Q holds, with a constant which depends only on $`C'`$, for all $`T`$ with $`\Delta(T)\le e^{C'q(T)}`$ and for all images $`T`$ of sets $`T''`$ as in (d). By the proof of Proposition C (b) there are then sets as in (1.1) for this $`T`$ and every $`c\in(0,1)`$, with a constant $`C_F`$ which depends only on $`C'`$. Every finite $`T`$ with $`q=q(T)\ge1`$ is the image of a set $`T''\subset\{-1,0,1\}^q`$ which generates $`ℤ^q`$: let $`Q\subset T`$ be quasi-independent with $`q`$ elements, map the unit vectors to the elements of $`Q`$, and use (0.2). By Hadamard's inequality $`\Delta(T'')\le q^{q/2}`$. So (a) for this $`T''`$ gives again the bound with the logarithmic loss. To remove the loss in this way, one has to find for each $`T`$ a better set $`T''`$. Part (c) is not used in this note. (Added after the audit, from the second report: the converse of the first statement in (b) is true, too; if $`\Delta(T)=1`$, then $`q(T)=r`$. For if $`R\subset T`$ is linearly dependent and minimal with this property, Cramer's rule and $`\Delta(T)=1`$ give a relation on $`R`$ with all coefficients $`\pm1`$; so quasi-independent subsets of $`T`$ are linearly independent. Hence $`q(T)=r`$ holds exactly for the unimodular systems.)

In general $`q(T)`$ can be much larger than $`r`$; for $`T=\{1,2,4,\dots,2^{n-1}\}\subsetℤ`$ we have $`r=1`$ and $`q(T)=n`$. An example for (b) is $`T=\{e_i-e_j:0\le i<j\le n\}\subsetℤ^{n+1}`$ with $`q(T)=r=n`$: if the pairs $`\{i,j\}`$ of a subset of $`T`$ contain a cycle of the complete graph on $`\{0,\dots,n\}`$, the elements of the cycle have a relation with coefficients $`\pm1`$, and a subset without cycles is linearly independent. Here $`nT_0`$ is the set of the $`x\inℤ^{n+1}`$ with $`\sum x_i=0`$ and $`\sum|x_i|\le2n`$ (combine positive with negative units). For $`i=\lfloor\frac{3-\sqrt5}2n\rfloor\ge1`$ it contains $`\binom{n+1}i\binom{n-1}{i-1}\binom{2n-i}n`$ elements $`x`$ with $`\sum|x_j|=2n`$ and exactly $`i`$ positive coordinates (choose these coordinates, a composition of $`n`$ into $`i`$ positive parts, and a decomposition of $`-n`$ into $`n+1-i`$ nonpositive parts). By Stirling's formula the $`n`$-th root of this number tends to $`((1+\sqrt5)/2)^5=11.09\dots`$. (Added after the audit: the second auditor computed $`|nT_0|`$ for $`n\le8`$; it is $`\sum_k\binom nk^2\binom{n+k}k`$, the Apéry numbers $`3,19,147,1251,\dots`$, whose $`n`$-th root has the same limit.) By the map in the proof of Proposition C (c), which preserves $`q(T)`$ and $`|q(T)\,T_0|`$, such sets have images in $`ℤ`$; so (b) gives a class of sets of integers for which the inequality of Question Q holds, and the constant $`C_0`$ in Question Q is at least $`((1+\sqrt5)/2)^5>11`$.

## 2. Tools

**Fact 1 (subset sums; [W], Lemma 1).** *Let $`y_1,\dots,y_J`$ be elements of an abelian group, not necessarily different, and let $`q`$ be the largest number of elements of a set $`I\subset\{1,\dots,J\}`$ such that $`\sum_{i\in I}\varepsilon_iy_i=0`$ with $`\varepsilon_i\in\{-1,0,1\}`$ holds only if all $`\varepsilon_i`$ are $`0`$. Then the sums $`\sum_{i\in I}y_i`$, $`I\subset\{1,\dots,J\}`$, take at most $`\sum_{j=0}^q\binom Jj`$ values; for $`J\ge q\ge1`$ this is at most $`(eJ/q)^q`$.*

*Proof.* For each value $`z`$ let $`I_z`$ be the set $`I`$ with the sum $`z`$ for which $`\sum_{i\in I}2^i`$ is smallest. Suppose that $`D\subset\{1,\dots,J\}`$ is shattered by the sets $`I_z`$, and that $`\sum_{i\in D}\varepsilon_iy_i=0`$ with $`\varepsilon_i\in\{-1,0,1\}`$, not all $`0`$; we may assume that $`\varepsilon_i=1`$ for the largest $`i`$ with $`\varepsilon_i\ne0`$. Let $`D_\pm=\{i\in D:\varepsilon_i=\pm1\}`$, and choose $`z`$ with $`I_z\cap D=D_+`$. Then $`(I_z\setminus D_+)\cup D_-`$ has the same sum $`z`$ and a smaller number $`\sum2^i`$, a contradiction. So shattered sets have at most $`q`$ elements, and the lemma of Sauer and Shelah gives the assertion. $`\square`$

If $`y_i`$, $`i\in I`$, have no relation as in Fact 1, then they are different from each other and form a quasi-independent set. So for $`y_i\in T`$ the number $`q`$ of Fact 1 is at most $`q(T)`$.

**Fact 2 (capturing characters; [W], Proposition 3 (a), (b)).** *There is an absolute constant $`C_3`$ such that for every finite $`E\subset\Gamma`$ with $`q(E)\ge1`$ and every $`\eta\in(0,1]`$ there is a probability measure $`\sigma`$ on $`G`$ with a density of at most $`(2/\eta)^{C_3q(E)}`$, with $`0\le\hat\sigma(\chi)\le1`$ for all $`\chi\in\Gamma`$ and $`\hat\sigma(\chi)\ge1-\frac{\eta^2}2`$ for all $`\chi\in E`$.*

*Proof.* Let $`c=\eta^2/2`$, $`q=q(E)`$ and $`S_0=\{0\}`$. As long as there is $`y\in E`$ with $`|S_j\cup(S_j+y)|\ge(1+c)|S_j|`$, choose such a $`y=y_{j+1}`$ and put $`S_{j+1}=S_j\cup(S_j+y_{j+1})`$. Then $`S_J`$ is the set of the subset sums of $`y_1,\dots,y_J`$, and by Fact 1 $`(1+c)^J\le|S_J|\le(eJ/q)^q`$ if $`J\ge q`$. Since $`\log(1+c)\ge c/2`$, this gives $`J\le Uq`$ with $`U=\frac{16}c\log\frac2c`$; for $`J<q`$ this is trivial, because $`U\ge1`$. So the procedure stops, and the last set $`S`$ has at most $`(eU)^q\le(2/\eta)^{C_3q}`$ elements (for $`J<q`$ because $`|S|\le2^J`$). At the end $`|S\cap(S+\chi)|>(1-c)|S|`$ for all $`\chi\in E`$. The measure $`\sigma=|S|^{-1}|\sum_{s\in S}s|^2dx`$ has the coefficients $`\hat\sigma(\chi)=|S\cap(S+\chi)|/|S|`$ and a density of at most $`|S|`$. $`\square`$

**Fact 3 (the rank of the set of large coefficients).** *Let $`\nu`$ be a probability measure on $`G`$ with a density in $`L^2(G)`$, $`\delta\in(0,1]`$ and $`E=\{\chi\ne0:|\hat\nu(\chi)|>\delta\}`$. Then $`q(E)\le2\delta^{-4}\log\sum_\chi|\hat\nu(\chi)|^4`$.*

*Proof.* Let $`Q\subset E`$ be quasi-independent, $`n=|Q|`$, and let $`\nu_1=\nu*\tilde\nu`$, $`\tilde\nu(B)=\nu(-B)`$. Then $`\hat\nu_1=|\hat\nu|^2`$, and $`\int\mathrm{Re}\,b\,d\nu_1>\delta^2`$ for $`b\in Q`$. For $`t>0`$ we have $`e^{tu}\le\cosh t+u\sinh t`$ for $`|u|\le1`$, and since $`Q`$ is quasi-independent,
```math
\int e^{t\sum_{b\in Q}\mathrm{Re}\,b}dx\le(\cosh t)^n\int\prod_{b\in Q}(1+\tanh t\;\mathrm{Re}\,b)\,dx=(\cosh t)^n\le e^{nt^2/2}.
```
By (0.1) $`nt\delta^2\le D(\nu_1\|dx)+nt^2/2`$. With $`t=\delta^2`$ we get $`n\delta^4/2\le D(\nu_1\|dx)`$. If $`h`$ is the density of $`\nu_1`$, then $`D(\nu_1\|dx)\le\log\int h^2dx=\log\sum_\chi|\hat\nu(\chi)|^4`$ by Jensen's inequality and Parseval's equation. $`\square`$

**Lemma 4 (exact projections and Følner sets).** *Let $`G`$ be connected and $`\nu=g\,dx`$ a probability measure on $`G`$. Let $`S'\subset S\subset\Gamma`$ be finite and not empty, $`T\subset\Gamma`$ finite, $`c\in(0,1)`$, $`S'+T\subset S`$ and $`|S'|\ge(1-c)|S|`$. There is a measurable function $`k`$ on $`G\times G`$ with $`0\le k\le|S|`$,*
```math
\int k(x,x')\,d\nu(x')=1\ \text{ for almost all }x,\qquad\int k(x,x')\,d\nu(x)=1\ \text{ for almost all }x',
```
*such that for the orthogonal projection $`\Pi_T`$ of $`L^2(\nu)`$ onto $`\mathrm{span}(T)`$ and all measurable $`a`$ with* $`|a|\le1`$
```math
\|\Pi_Ta\|^2\le2c+2\iint k(x,x')\,\overline{a(x)}\,a(x')\,d\nu(x)\,d\nu(x').
```

The point is that $`T`$ enters only through $`S`$ and $`S'`$, that there is no condition on the coefficients of $`\Pi_Ta`$, and that both marginals of $`k\,\nu\otimes\nu`$ are equal to $`\nu`$.

*Proof.* (i) *Weights.* Let $`n=|S|`$ and $`s(x)=(s(x))_{s\in S}\inℂ^S`$, so $`|s(x)|^2=n`$; let $`\mu`$ be the image of $`\nu`$ under $`x\mapsto s(x)`$. Since $`G`$ is connected, a trigonometric polynomial $`\ne0`$ vanishes only on a set of Haar measure $`0`$ (its characters generate a group isomorphic to some $`ℤ^r`$, and the statement is well known on $`𝕋^r`$). So $`\mu`$ gives no mass to hyperplanes. We need a positive definite matrix $`B`$ with
```math
n\int\frac{v\otimes\bar v}{\langle B^{-1}v,v\rangle}\,d\mu(v)=B .\qquad(2.1)
```
This is the radial isotropic position of Barthe and Forster (see Section 7); here is a short proof. For positive definite $`R`$ let $`\Phi(R)=\int\log\langle Rv,v\rangle\,d\mu-\frac1n\log\det R`$; then $`\Phi(\lambda R)=\Phi(R)`$ for $`\lambda>0`$. By compactness of the unit sphere there is $`\eta>0`$ with $`\mu\{v:|\langle v,e\rangle|<\eta|v|\}\le\frac1{2n}`$ for all unit vectors $`e`$. Let $`\det R=1`$, and let $`e^{\alpha_1}\ge\dots\ge e^{\alpha_n}`$ be the eigenvalues of $`R`$. Then $`\alpha_1\ge0`$ and $`\alpha_n\ge-(n-1)\alpha_1`$; $`\langle Rv,v\rangle`$ is at least $`e^{\alpha_n}|v|^2`$, and at least $`e^{\alpha_1}\eta^2|v|^2`$ outside of a set of measure at most $`\frac1{2n}`$. So $`\Phi(R)\ge(1-\frac1{2n})\alpha_1+\frac1{2n}\alpha_n-C_\eta\ge\frac12\alpha_1-C_\eta`$. Hence $`\Phi`$ has a minimum on $`\{\det R=1\}`$, and so on all positive definite matrices. At a minimum $`\int\langle Rv,v\rangle^{-1}v\otimes\bar v\,d\mu=\frac1nR^{-1}`$; this is (2.1) for $`B=R^{-1}`$.

Let $`w(x)=(n/\langle B^{-1}s(x),s(x)\rangle)^{1/2}`$; it is bounded from above and from below. By (2.1) $`B`$ is the Gram matrix of the functions $`w\cdot s`$, $`s\in S`$, in $`L^2(\nu)`$. Let $`W=w\cdot\mathrm{span}(S)`$ and $`W'=w\cdot\mathrm{span}(S')\subset W`$, let $`P,P'`$ be the orthogonal projections of $`L^2(\nu)`$ onto $`W,W'`$, and $`K_S,K'`$ their kernels. Then $`K_S(x,x)=w(x)^2\langle B^{-1}s(x),s(x)\rangle=|S|`$ for all $`x`$, $`0\le K'(x,x)\le|S|`$, because $`K_S-K'`$ is the kernel of the orthogonal projection onto the orthogonal complement of $`W'`$ in $`W`$, and $`\int K'(x,x)\,d\nu=\dim W'=|S'|`$.

(ii) Put $`k(x,x')=|S|^{-1}|K_S(x,x')|^2`$. Since $`\int|K_S(x,x')|^2d\nu(x')=K_S(x,x)=|S|`$ and $`K_S(x',x)=\overline{K_S(x,x')}`$, both conditions on the marginals hold; and $`|K_S(x,x')|^2\le K_S(x,x)K_S(x',x')=|S|^2`$.

(iii) Let $`h=\Pi_Ta`$. The function $`1-K'(x,x)/|S|`$ has values in $`[0,1]`$ and the integral $`1-|S'|/|S|\le c`$. Hence
```math
\|h\|^2=\int\bar h\,a\,d\nu=\frac1{|S|}\int\bar h\,a\,K'(x,x)\,d\nu+R,\qquad|R|\le c^{1/2}\|h\| .
```
We denote the operators of multiplication by $`h`$ and $`a`$ by the same letters. Then $`\int\bar h\,a\,K'(x,x)\,d\nu=\mathrm{tr}(P'\bar haP')=\langle aP',hP'\rangle_{HS}`$. Because of $`S'+T\subset S`$ we have $`h\,W'\subset W`$, that is, $`hP'=PhP'`$. Therefore
```math
|\langle aP',hP'\rangle_{HS}|=|\langle PaP',hP'\rangle_{HS}|\le\|PaP\|_{HS}\,\|hP'\|_{HS},
```
where we used $`PaP'=(PaP)P'`$. Here $`\|hP'\|_{HS}^2=\int|h|^2K'(x,x)\,d\nu\le|S|\,\|h\|^2`$ and $`\|PaP\|_{HS}^2=\iint|K_S(x,x')|^2\,\overline{a(x)}\,a(x')\,d\nu\,d\nu`$. So $`\|h\|^2\le\|h\|\bigl(c^{1/2}+(\iint k\,\overline{a(x)}a(x')\,d\nu\,d\nu)^{1/2}\bigr)`$, and the assertion follows. $`\square`$

(Added after the audit: the first auditor found that the inequality of Lemma 4 holds with $`c+\iint k(x,x')\,\overline{a(x)}\,a(x')\,d\nu(x)\,d\nu(x')`$ on the right side, that is, without the factor $`2`$; see Section 5 of `AUDIT-SUMSETS-AND-THE-FIRST-PART-1.md`.)

## 3. Proof of Theorem A and Corollary A1

Let $`M=\kappa K^{-1/2}(g_a)_{a\in A}`$; so (0.4) holds. Let $`\beta\in(0,1]`$ and assume $`F(6\kappa^2)+1\le\beta d`$; $`\beta`$ will be chosen at the end.

*Step 1: $`𝔼\log Z_M\ge\frac12\kappa^2d-3\beta^{1/2}d`$.* By (0.4) $`𝔼Z_M=e^{\kappa^2d/2}`$ and $`𝔼Z_M^2=\iint e^{\kappa^2d+\kappa^2X(x-x')}dx\,dx'=e^{\kappa^2d+F(\kappa^2)}`$. By the inequality of Paley and Zygmund $`Z_M\ge\frac12𝔼Z_M`$ with probability at least $`\frac14e^{-F(\kappa^2)}`$. As a function of $`(g_a)\inℂ^A=ℝ^{2|A|}`$, $`\log Z_M`$ has the Lipschitz constant $`\kappa K^{-1/2}|A|^{1/2}=\kappa d^{1/2}`$. So $`\log Z_M\ge𝔼\log Z_M+r`$ has probability at most $`e^{-r^2/(2\kappa^2d)}`$. For $`r=\kappa(2d(F(\kappa^2)+2))^{1/2}`$ this is $`e^{-2-F(\kappa^2)}<\frac14e^{-F(\kappa^2)}`$. Hence $`𝔼\log Z_M\ge\frac12\kappa^2d-\log2-r`$. Here $`F(\kappa^2)+2\le\beta d+1\le2\beta d`$; so $`r\le2\kappa\beta^{1/2}d\le2\beta^{1/2}d`$, and $`\log2\le\beta d\le\beta^{1/2}d`$.

*Step 2: $`𝔼\log\sum_\chi|\hat\nu_M(\chi)|^4\le13\beta^{1/2}d`$.* We have $`\sum_\chi|\hat\nu_M(\chi)|^4=Z_M^{-4}I_M`$ with
```math
I_M=\iiint\exp\bigl(H_M(x_1)+H_M(x_2)+H_M(x_3)+H_M(x_4)\bigr)dx\,du\,dw,\quad x_1=x,\ x_2=x-u,\ x_3=x-w,\ x_4=x_1-x_2+x_3=x-w+u .
```
The differences $`x_i-x_j`$, $`i<j`$, are $`u`$, $`-u`$, $`w-u`$ (twice), $`w`$ and $`w-2u`$, and $`X`$ is even. By (0.4)
```math
𝔼I_M=e^{2\kappa^2d}\iint\exp\bigl(\kappa^2[2X(u)+2X(w-u)+X(w)+X(w-2u)]\bigr)du\,dw\le e^{2\kappa^2d+F(6\kappa^2)}
```
by Hölder's inequality with the exponents $`3,3,6,6`$, because each of $`u`$, $`w-u`$, $`w`$, $`w-2u`$ is uniformly distributed on $`G`$ (for fixed $`u`$ the maps from $`w`$ to $`w-u`$, $`w`$ and $`w-2u`$ are translations). So $`𝔼\log I_M\le2\kappa^2d+\beta d`$, and by Step 1 $`-4\,𝔼\log Z_M\le-2\kappa^2d+12\beta^{1/2}d`$.

*Step 3: the signed measure.* Let $`E_M=\{\chi\ne0:|\hat\nu_M(\chi)|>\delta\}`$; this is a finite set. By Fact 3 and Step 2
```math
𝔼\,q(E_M)\le26\,\delta^{-4}\beta^{1/2}d.\qquad(3.1)
```
Let $`\eta=(2\delta)^{1/2}\le1`$ and $`L=C_3\log(2/\eta)`$. If $`q(E_M)\ge1`$, let $`\sigma_M`$ be the measure of Fact 2 for $`E=E_M`$ and $`\eta`$; if $`E_M=\emptyset`$, let $`\sigma_M=dx`$. (Fix one measure for each finite set $`E`$. The sets $`E_M`$ are contained in the countable group generated by $`A`$; so $`\sigma_M`$ depends on $`M`$ in a measurable way.) Put
```math
\mu_M=\nu_M-\nu_M*\sigma_M .
```
Then $`\|\mu_M\|\le2`$ and $`\hat\mu_M(\chi)=\hat\nu_M(\chi)(1-\hat\sigma_M(\chi))`$. This is $`0`$ for $`\chi=0`$; for $`\chi\in E_M`$ its modulus is at most $`1-\hat\sigma_M(\chi)\le\eta^2/2=\delta`$; for the other $`\chi\ne0`$ it is at most $`|\hat\nu_M(\chi)|\le\delta`$, since $`0\le\hat\sigma_M\le1`$. So $`|\hat\mu_M|\le\delta`$ on $`\Gamma`$. The coefficients of $`\mu_M`$ are exact multiples of those of $`\nu_M`$; no estimate for many characters at the same time is needed.

*Step 4: the smoothed measure has little energy.* The density of $`\nu_M*\sigma_M`$ is at most the supremum of the density of $`\sigma_M`$; hence $`D(\nu_M*\sigma_M\|dx)\le L\,q(E_M)`$. By (0.1)
```math
\int H_M\,d(\nu_M*\sigma_M)\le4L\,q(E_M)+4\log\int e^{H_M/4}dx,
```
and $`𝔼\log\int e^{H_M/4}dx\le\log𝔼\int e^{H_M/4}dx=\kappa^2d/32`$. With (3.1) we get
```math
𝔼\int H_M\,d(\nu_M*\sigma_M)\le104\,L\,\delta^{-4}\beta^{1/2}d+\tfrac18\kappa^2d .
```

*Step 5: end of the proof.* Since $`0\le D(\nu_M\|dx)=\int H_M\,d\nu_M-\log Z_M`$, Step 1 gives $`𝔼\int H_M\,d\nu_M\ge\frac12\kappa^2d-3\beta^{1/2}d`$. So
```math
𝔼\int H_M\,d\mu_M\ge\tfrac38\kappa^2d-(3+104L\delta^{-4})\beta^{1/2}d\ge\tfrac14\kappa^2d,
```
if $`\beta=\beta_0`$ is chosen, depending on $`\kappa`$ and $`\delta`$ only, such that $`(3+104L\delta^{-4})\beta_0^{1/2}\le\kappa^2/8`$. By (0.3) $`𝔼\|p_M\|_\infty\le\kappa K^{-1/2}(|A|d)^{1/2}=\kappa d`$. Hence $`𝔼\bigl(\int H_M\,d\mu_M-\frac\kappa8\|p_M\|_\infty\bigr)>0`$, and there is $`M`$ with $`\int H_M\,d\mu_M>\frac\kappa8\|p_M\|_\infty`$. In particular $`p_M\ne0`$. The measure $`\mu=\frac12\mu_M`$ is real, $`\|\mu\|\le1`$, $`|\hat\mu|\le\delta`$, and with $`p=p_M/\|p_M\|_\infty`$ we have $`\mathrm{Re}\int p\,d\mu>\kappa/16`$. $`\square`$

*Proof of Corollary A1.* Let $`p`$ and $`\mu`$ be as at the end of the proof of Theorem A. Then $`\kappa/16<|\int(p-h)\,d\mu|+|\int h\,d\mu|\le\|p-h\|_\infty+\delta\sum_\chi|\hat h(\chi)|`$. If $`\|p-h\|_\infty\le\kappa/32`$, the last sum is at least $`\kappa/(32\delta)`$. $`\square`$

## 4. Proof of Theorem B

$`N_\delta(A)`$, $`F`$ and the condition (0.3) on $`d`$ depend only on $`A`$ as a subset of $`\langle A\rangle`$; so let $`\Gamma=\langle A\rangle\congℤ^r`$ and $`G=𝕋^r`$. For $`M\inℂ^A`$ let $`V(M)=\max_{\nu\in P_\delta}(\int H_M\,d\nu-D(\nu\|dx))`$.

*4.1. The variational problem on $`𝕋^r`$.* In [BE], Section 2, and in [W] the group $`G`$ is finite, and in [BE] $`d=\log|\langle A\rangle|`$, which is infinite here. The number $`d`$ of Section 0 takes its place: Sections 2.1 and 2.2 of [BE] and the estimates of the expectations in Section 2.5 of [BE] use $`d`$ only through $`K=|A|/d`$ and $`X(0)=d`$. The following changes are needed. $`P_\delta`$ is weak* compact, and $`D(\cdot\|dx)`$ is weak* lower semicontinuous and strictly convex where it is finite; since $`dx\in P_\delta`$, $`V(M)\ge0`$, and the maximum is attained at exactly one measure $`\nu^M`$, with $`D(\nu^M\|dx)<\infty`$; so $`\nu^M=g\,dx`$. By the Riemann–Lebesgue lemma the set $`\mathrm{Act}(M)=\{\chi\ne0:|\widehat{\nu^M}(\chi)|=\delta\}`$ is finite, and $`|\widehat{\nu^M}|`$ has on the other $`\chi\ne0`$ a supremum smaller than $`\delta`$. Let $`T=\mathrm{Act}(M)\cup\{0\}=-T`$, and let $`\Pi_M`$ be the orthogonal projection of $`L^2(\nu^M)`$ onto $`\mathrm{span}(T)`$; it commutes with complex conjugation. On the finite-dimensional space $`\mathrm{span}(T)`$ the norm of $`L^2(\nu^M)`$ is equivalent to the maximum norm, because a polynomial $`\ne0`$ vanishes only on a null set. Hence for $`H_\xi=\mathrm{Re}\sum\xi_aa`$ the function $`f=H_\xi-\Pi_MH_\xi`$ is bounded by $`C_M\sum|\xi_a|`$, and $`\log g`$ is integrable with respect to $`\nu^M`$ because $`D(\nu^M\|dx)<\infty`$. With these remarks the proofs of Lemma 2.1 of [BE], in the form with $`\Pi_M`$ used in [W], proof of Proposition 1 (i), and of Lemmas 2.2 and 2.3 of [BE] hold without other changes. In Section 2.5 of [BE] the estimate $`\sum_\chi|\hat\nu_M(\chi)|^4\le|\Gamma|`$, which serves only to show that an expectation is finite, is replaced by $`\sum|\hat\nu_M|^4\le\int(d\nu_M/dx)^2dx\le e^{4\sum|M_a|}`$; the sum is a continuous function of $`M`$.

*4.2. The loss.* Let $`\omega(M)=|A|^{-1}\sum_a\|\Pi_Ma\|^2`$ (norms in $`L^2(\nu^M)`$) and $`D_M=D(\nu^M\|\nu_M)`$. Since $`\Pi_M`$ commutes with complex conjugation, $`\|\Pi_Ma\|^2=\|\Pi_M\mathrm{Re}\,a\|^2+\|\Pi_M\mathrm{Im}\,a\|^2`$; so this is the number $`\omega(M)`$ of [W], proof of Proposition 1 (i). We claim that for every $`c\in(0,1)`$
```math
\omega(M)\le2c+\frac1{\kappa^2d}\Bigl(C_F\log\tfrac2c\;q(\mathrm{Act}(M))+2D_M+\log\iint e^{2\kappa^2X(x-x')}d\nu_M\,d\nu_M\Bigr).\qquad(4.1)
```
Take the sets $`S'\subset S`$ of (F) for $`\mathrm{Act}(M)`$ and $`c`$; since $`S'\subset S`$, we also have $`S'+T\subset S`$ (if $`\mathrm{Act}(M)=\emptyset`$, let $`S'=S=\{0\}`$). Let $`\nu_2=k\,\nu^M\otimes\nu^M`$ with the function $`k`$ of Lemma 4 for $`\nu=\nu^M`$. We apply Lemma 4 to each $`a\in A`$ and take the mean:
```math
\omega(M)\le2c+\frac2{|A|}\sum_a\int\overline{a(x)}a(x')\,d\nu_2=2c+\frac2d\int X(x-x')\,d\nu_2 .
```
Since both marginals of $`\nu_2`$ are equal to $`\nu^M`$ and $`k\le|S|`$, $`D(\nu_2\|\nu_M\otimes\nu_M)=D(\nu_2\|\nu^M\otimes\nu^M)+2D_M\le\log|S|+2D_M`$. (0.1) for the function $`2\kappa^2X(x-x')`$ gives (4.1).

*4.3. The differential inequality.* Let $`M(t)=\kappa K^{-1/2}W(t)`$, $`0\le t\le1`$, with a Brownian motion $`W`$ in $`ℂ^A`$ such that $`W(1)\sim(g_a)`$, let $`y(t)=\frac12\kappa^2t-d^{-1}\,𝔼\,V(M(t))`$ as in [BE], and $`\beta=F(3\kappa^2)/d`$. Since $`V(M)=\log Z_M-D_M`$ and $`𝔼\log Z_{M(t)}\le\frac12\kappa^2td`$ by Jensen's inequality, $`𝔼\,D_{M(t)}\le y(t)d`$. By [BE], Lemma 2.3, $`q(\mathrm{Act}(M))\le4\delta^{-4}(2D_M+\frac12\log\sum_\chi|\hat\nu_M(\chi)|^4)`$. By [BE], Section 2.5, the expectations of $`\log\sum|\hat\nu_M|^4`$ and of the last term in (4.1) at $`M=M(t)`$ are at most $`(2\beta+4y(t))d`$ and $`(\beta+2y(t))d`$. With the bound for $`q(\mathrm{Act}(M))`$ inserted, the right side of (4.1) is a continuous function $`\Phi\ge\omega`$ with $`𝔼\,\Phi(M(t))<\infty`$. So Lemma 2.2 of [BE], that is, $`D^+y(t)\le\frac{\kappa^2}2\,𝔼\,\Phi(M(t))`$, gives for every $`c\in(0,1)`$, which may depend on $`t`$ but not on $`M`$,
```math
D^+y(t)\le\kappa^2c+\tfrac12\bigl(1+4\delta^{-4}C_F\log\tfrac2c\bigr)(4y(t)+\beta).
```
As in [W], proof of Proposition 4, $`0<z(t):=y(t)+\beta<1`$ for $`0\le t<1`$ if $`\beta\le\frac12`$ (and $`\beta>0`$, since $`X`$ is not constant). We take $`c=z(t)`$ and get $`D^+z\le C_5\,z\log(4/z)`$ with $`C_5=3+8\delta^{-4}C_F`$. So $`e^{C_5t}\log(4/z(t))`$ is nondecreasing, and $`z(1)\le4(\beta/4)^{\exp(-C_5)}\le\frac14\kappa^2`$ if $`\beta\le\beta_0:=4(\kappa^2/16)^{\exp(C_5)}`$. As in the proof of Proposition 1 of [W] this gives $`N_\delta(A)\ge\kappa/4`$. $`\square`$

*Remark.* The order $`\log(2/c)`$ in (1.1) is important. The proof works with a positive nonincreasing function $`L(c)`$ in place of $`C_F\log(2/c)`$ if $`\int_0\frac{dz}{zL(z)}=\infty`$. With $`L(c)=c^{-s}`$, $`s>0`$, it gives no bound for $`z(1)`$ which tends to $`0`$ with $`\beta`$. A constant $`c`$ is not enough either: then the inequality above only gives a bound for $`y(1)`$ of the order $`\kappa^2c\,(2/c)^{8\delta^{-4}C_F}/(1+\delta^{-4}C_F\log(2/c))`$, and since $`8\delta^{-4}C_F\ge8`$, this is larger than $`\kappa^2`$ for every $`c\in(0,1)`$, while $`y(1)\le\frac12\kappa^2`$ is trivial because $`V\ge0`$.

## 5. Proofs of Propositions C, D and E

*Proof of Proposition C.* (a) Let $`x\in mT_0`$. Then $`x=\sum_{t\in T}a_tt`$ with integers $`a_t`$ and $`\sum|a_t|\le m`$. Among all such representations choose one with the smallest number of elements of $`R=\{t:a_t\ne0\}`$. We claim that $`R`$ is quasi-independent. If not, there are $`n_t\in\{-1,0,1\}`$ $`(t\in R)`$, not all $`0`$, with $`\sum_{t\in R}n_tt=0`$, and we may assume $`\sum_{t\in R}\mathrm{sgn}(a_t)n_t\le0`$ (otherwise replace $`n`$ by $`-n`$). As not all $`n_t`$ are $`0`$, there is $`t`$ with $`\mathrm{sgn}(a_t)n_t=-1`$. Let $`k\ge1`$ be the smallest of the numbers $`|a_t|`$ over these $`t`$, and $`a'_t=a_t+kn_t`$. Then $`\sum a'_tt=x`$; for $`\mathrm{sgn}(a_t)n_t=\mp1`$ we have $`|a'_t|=|a_t|\mp k`$. So $`\sum|a'_t|=\sum|a_t|+k\sum\mathrm{sgn}(a_t)n_t\le m`$, and $`a'`$ vanishes at one of the elements of $`R`$, a contradiction. This proves the claim, and $`|R|\le q`$. Now write $`a_t=2b_t+r_t`$ with $`r_t\in\{-1,0,1\}`$ and $`|a_t|=2|b_t|+|r_t|`$. Then $`x=2x'+y`$ with $`x'=\sum b_tt\in\lfloor m/2\rfloor T_0`$ and $`y=\sum_{t\in R}r_tt\in qT_0`$. So $`x`$ is determined by the pair $`(x',y)`$, which gives the first assertion. For the second let $`m_0=uq`$ and $`m_{j+1}=\lfloor m_j/2\rfloor`$. For $`k=\lceil\log_2u\rceil`$ we have $`m_k\le uq2^{-k}\le q`$, and $`k`$ applications of the first assertion give $`|uqT_0|\le|qT_0|^k|m_kT_0|\le|qT_0|^{k+1}`$.

(b) Let $`T\subset\Gamma`$ be finite, $`q=q(T)\ge1`$ and $`c\in(0,1)`$. By (a) $`|uqT_0|\le C_0^{q(2+\log_2u)}`$ for all integers $`u\ge1`$. If $`|jT_0|<(1-c)|(j+1)T_0|`$ for all $`0\le j<uq`$, then $`e^{cuq}\le(1-c)^{-uq}<|uqT_0|`$, hence $`cu<(2+\log_2u)\log C_0`$, and so $`u\le C'c^{-1}\log(2/c)`$ with $`C'`$ depending on $`C_0`$. Let $`u`$ be the smallest integer greater than $`C'c^{-1}\log(2/c)`$. There is $`j<uq`$ with $`|jT_0|\ge(1-c)|(j+1)T_0|`$. Put $`S'=jT_0`$ and $`S=(j+1)T_0`$. Since $`0\in T_0`$ and $`T\subset T_0`$, $`S'\subset S`$ and $`S'+T\subset S`$; and $`\log|S|\le\log|uqT_0|\le q(2+\log_2u)\log C_0\le C_F\log(2/c)\,q`$ with $`C_F`$ depending on $`C_0`$.

(c) Let $`T\subsetℤ^r`$ be finite, $`q=q(T)\ge1`$, and let $`\Sigma`$ be the set of the sums $`\sum_{t\in T}n_tt`$ with $`n_t\in\{-1,0,1\}`$; so $`0\in\Sigma`$ and $`T\subset\Sigma`$. Let $`B`$ be the maximum of the absolute values of the coordinates of the elements of $`\Sigma\cup qT_0`$, $`R=4B+1`$ and $`\varphi(x)=\sum_{i=1}^rx_iR^{i-1}`$. If $`\varphi(z)=0`$ for $`z\inℤ^r`$ with $`|z_i|\le2B`$, then $`R`$ divides $`z_1`$, so $`z_1=0`$, and by induction $`z=0`$. Hence $`\varphi`$ is injective on $`\Sigma\cup qT_0`$. It is a homomorphism; so it is a bijection of $`T`$ onto $`\varphi(T)`$, and since $`0\in\Sigma`$, a subset $`Q`$ of $`T`$ is quasi-independent if and only if $`\varphi(Q)`$ is. Hence $`q(\varphi(T))=q`$. Moreover $`\varphi(T)_0=\varphi(T_0)`$ and $`\varphi(qT_0)=q\varphi(T)_0`$. So $`|qT_0|=|q\varphi(T)_0|\le C_0^q`$ by the hypothesis for $`\varphi(T)\subsetℤ`$.

(d) Let $`B=T\cup\{0\}`$ and $`q=q(T)`$. Then $`S'+B\subset S`$, so $`|S'+B|\le(1-c)^{-1}|S'|`$. By the inequality of Plünnecke and Ruzsa $`|qB-qB|\le(1-c)^{-2q}|S'|\le(1-c)^{-2q}e^{Lq}`$. Each element of $`qT_0`$ is a sum of $`q`$ elements of $`T\cup(-T)\cup\{0\}`$; so $`qT_0\subset qB-qB`$. The same argument with $`uq`$ in place of $`q`$ gives $`|uqT_0|\le(1-c)^{-2uq}e^{Lq}`$. If $`L=C_F\log(2/c)`$, $`c\le\frac12`$ and $`u=\lceil1/c\rceil`$, then $`(1-c)^{-1}\le4^c`$ and $`cu\le\frac32`$, so $`(1-c)^{-2u}\le4^{2cu}\le64\le(2u)^3`$, and $`2/c\le2u`$; hence $`|uqT_0|\le(2u)^{(C_F+3)q}`$. $`\square`$

*Proof of Proposition D.* Let $`P_w`$ be the maximum of $`ℙ(\sum_{i\le w}\varepsilon_iY_i=z)`$ over $`\varepsilon\in\{-1,1\}^w`$ and $`z`$. By conditioning on the last term we see that $`P_w`$ does not increase with $`w`$. Let $`N=4uq`$, and let $`\xi,\xi'`$ be independent and uniform in $`\{0,1\}^N`$, independent of the $`Y_i`$. By Hoeffding's inequality the vector $`\xi-\xi'`$ has fewer than $`N/4`$ nonzero entries with probability at most $`e^{-N/8}`$. If it has $`w\ge N/4=uq`$ nonzero entries, then given $`\xi,\xi'`$ the probability of $`\sum\xi_iY_i=\sum\xi'_iY_i`$ is at most $`P_w\le P_{uq}`$, because the $`Y_i`$ have the same law. So there is a sequence $`y_1,\dots,y_N`$ in $`T`$ such that two independent random sums $`\sum\xi_iy_i`$, $`\sum\xi_i'y_i`$ are equal with probability at most $`P_{uq}+e^{-uq/2}`$. By the Cauchy–Schwarz inequality the sequence has at least $`(P_{uq}+e^{-uq/2})^{-1}`$ different subset sums. By Fact 1 (and since $`x\mapsto(eN/x)^x`$ is increasing for $`x\le N`$) it has at most $`(eN/q)^q=(4eu)^q`$. Hence $`P_{uq}\ge(4eu)^{-q}-e^{-uq/2}`$. For $`u\ge11`$ we have $`e^{-uq/2}\le(8eu)^{-q}`$, and $`(4eu)^{-q}\ge2(8eu)^{-q}`$; so $`P_{uq}\ge(8eu)^{-q}`$, and $`C=22`$ is large enough. $`\square`$

*Proof of Proposition E.* We identify $`\langle T\rangle`$ with $`ℤ^r\subsetℝ^r`$. Let $`\Delta=\Delta(T)`$. If $`w_1,\dots,w_r\in T\cup(-T)`$ are linearly independent, then $`|\det(w_1,\dots,w_r)|`$ is the index of the subgroup generated by them; so $`|\det(w_1,\dots,w_r)|\le\Delta`$ for all $`w_1,\dots,w_r\in T\cup(-T)`$. Let $`B`$ be the closed Euclidean unit ball, $`|\cdot|`$ the Euclidean norm, $`\mathrm{vol}`$ the Lebesgue measure, and $`P=\mathrm{conv}(T_0)`$. $`P`$ is convex, symmetric and has interior points.

(i) *The ellipsoid of John.* Let $`E=A(B)`$, $`A\in GL_r(ℝ)`$, be the ellipsoid of smallest volume which contains $`P`$; it is unique, and since $`P=-P`$, its centre is $`0`$. Then $`B`$ is the ellipsoid of smallest volume which contains $`A^{-1}P`$. By the theorem of John there are points $`u_1,\dots,u_k\in A^{-1}P`$ with $`|u_j|=1`$ and weights $`p_j>0`$, $`\sum p_j=1`$, such that $`\sum_jp_ju_ju_j^{𝖳}=\frac1rI`$. A point of $`\mathrm{conv}(A^{-1}T_0)`$ with norm $`1`$ belongs to $`A^{-1}T_0`$, because all points of $`A^{-1}T_0`$ have norm at most $`1`$ and $`B`$ is strictly convex. So $`u_j=A^{-1}w_j`$ with $`w_j\in T\cup(-T)`$, and $`\sum_jp_jw_jw_j^{𝖳}=\frac1rAA^{𝖳}`$. By the formula of Cauchy and Binet
```math
\frac{(\det A)^2}{r^r}=\sum_{J}\Bigl(\prod_{j\in J}p_j\Bigr)\det(w_j:j\in J)^2\le\Delta^2\sum_J\prod_{j\in J}p_j\le\frac{\Delta^2}{r!},
```
where $`J`$ runs through the subsets of $`\{1,\dots,k\}`$ with $`r`$ elements; the last inequality holds because each product $`\prod_{j\in J}p_j`$ occurs $`r!`$ times in the expansion of $`(\sum_jp_j)^r=1`$. Hence
```math
(\det A)^2\le\frac{r^r}{r!}\Delta^2\le e^r\Delta^2 .\qquad(5.1)
```

(ii) *The Voronoi cell.* Let $`T'=A^{-1}T`$, $`P'=A^{-1}P=\mathrm{conv}(T'_0)`$ and $`L=A^{-1}ℤ^r`$. $`L`$ is a lattice, it is generated by $`T'`$, and its fundamental domains have the volume $`\mathrm{covol}(L)=|\det A|^{-1}`$. We have $`T'\subset B`$. Let $`V`$ be the set of all $`y\inℝ^r`$ with $`|y|\le|y-v|`$ for all $`v\in L`$, that is, with $`2\langle y,v\rangle\le|v|^2`$ for all $`v\in L`$. Each $`y\inℝ^r`$ has a nearest point $`v`$ in $`L`$, and then $`y\in v+V`$; and if $`y\in(v+V)\cap(v'+V)`$ with $`v\ne v'`$, then $`y`$ has the same distance from $`v`$ and $`v'`$. So the sets $`v+V`$, $`v\in L`$, cover $`ℝ^r`$ and overlap only in null sets, and $`\mathrm{vol}(V)=\mathrm{covol}(L)`$. For $`y\in V`$ and $`t\in T'`$ we use the condition for $`v=\pm t`$ and obtain $`|\langle y,t\rangle|\le\frac12|t|^2\le\frac12`$. So $`V\subset\frac12P'^\circ`$, where $`P'^\circ=\{y:|\langle y,t\rangle|\le1\text{ for all }t\in T'\}`$ is the polar body of $`P'`$. Hence
```math
\mathrm{vol}(P'^\circ)\ge2^r\,\mathrm{covol}(L).\qquad(5.2)
```
Here the number of elements of $`T'`$ plays no role. By the inequality of Blaschke and Santaló $`\mathrm{vol}(P')\,\mathrm{vol}(P'^\circ)\le\omega_r^2`$ with the volume $`\omega_r=\pi^{r/2}/\Gamma(\frac r2+1)`$ of $`B`$, and $`\omega_r\le(2\pi e/r)^{r/2}`$ because the gamma function satisfies $`\Gamma(s+1)\ge(s/e)^s`$. So $`\mathrm{vol}(P')\le(\pi e/r)^r\,\mathrm{covol}(L)^{-1}`$.

(iii) *Counting; proof of (a).* Let $`D'\subset T'`$ be a linearly independent set with $`r`$ elements, and let $`\Pi=\{\sum_{t\in D'}\theta_tt:\theta_t\in[0,1)\}`$. $`\Pi`$ contains exactly one point of each coset of $`\langle D'\rangle`$ in $`ℝ^r`$. For $`y\inℝ^r`$ the set $`y+L`$ consists of $`[L:\langle D'\rangle]`$ cosets of $`\langle D'\rangle`$; so $`y`$ belongs to exactly $`[L:\langle D'\rangle]`$ of the sets $`v+\Pi`$, $`v\in L`$. Every $`v\in mT'_0`$ belongs to $`L`$ and to $`mP'`$, and $`\Pi\subset rP'`$, because each element of $`\Pi`$ is $`r`$ times a convex combination of the elements of $`D'`$ and $`0`$. So the sets $`v+\Pi`$, $`v\in mT'_0`$, are contained in $`(m+r)P'`$ and cover each point at most $`[L:\langle D'\rangle]`$ times. Since $`\mathrm{vol}(\Pi)=[L:\langle D'\rangle]\,\mathrm{covol}(L)`$, we obtain
```math
|mT_0|=|mT'_0|\le\frac{(m+r)^r\,\mathrm{vol}(P')}{\mathrm{covol}(L)}\le\Bigl(\pi e\bigl(1+\tfrac mr\bigr)\Bigr)^r(\det A)^2\le\Bigl(\pi e^2\bigl(1+\tfrac mr\bigr)\Bigr)^r\Delta^2
```
by (5.1). Let $`q=q(T)`$ and $`m=uq`$. The function $`x\mapsto(1+\frac{uq}x)^x`$ is nondecreasing for $`x>0`$, and $`r\le q`$; so $`(1+\frac{uq}r)^r\le(1+u)^q`$. This proves (a).

(iv) *Proof of (b).* Let $`q(T)=r`$, let $`D\subset T`$ be linearly independent with $`r`$ elements, and let $`t\in T\setminus D`$. The set $`D\cup\{t\}`$ has more than $`q(T)`$ elements; so there is a relation $`\sum_{s\in D\cup\{t\}}n_ss=0`$ with $`n_s\in\{-1,0,1\}`$, not all $`0`$. Since $`D`$ is linearly independent, $`n_t=\pm1`$, and $`t=-n_t\sum_{s\in D}n_ss\in\langle D\rangle`$. So $`\langle D\rangle=\langle T\rangle`$. This holds for all $`D`$; hence $`\Delta(T)=1`$.

(v) *Proof of (c).* For $`x\in G`$ let $`\rho(x)`$ be the element $`\chi\mapsto\chi(x)`$ of the dual group of $`\langle T\rangle`$. The map $`\rho`$ is a continuous homomorphism of $`G`$ onto this dual group; it maps the Haar measure to the Haar measure, and the set in (c) is the inverse image of the set of the same form for $`\langle T\rangle`$. So we may assume $`\Gamma=\langle T\rangle`$. With the lattice $`L=A^{-1}ℤ^r`$ and the dual lattice $`L^*=\{y:\langle y,v\rangle\inℤ\text{ for all }v\in L\}`$ we may take $`G=ℝ^r/L^*`$, where $`t\in L`$ acts as the character $`y\mapsto e^{2\pi i\langle y,t\rangle}`$; the Haar measure is $`\mathrm{covol}(L)`$ times the Lebesgue measure, because $`\mathrm{covol}(L^*)=\mathrm{covol}(L)^{-1}`$. Let $`U=\frac{\eta}{2\pi}P'^\circ`$. For $`y\in U`$ and $`t\in T'`$ we have $`|e^{2\pi i\langle y,t\rangle}-1|\le2\pi|\langle y,t\rangle|\le\eta`$. The projection $`U\toℝ^r/L^*`$ is injective: if $`y,y'\in U`$ and $`z=y-y'\in L^*\setminus\{0\}`$, then $`|\langle z,t\rangle|\le\frac\eta\pi<1`$ and $`\langle z,t\rangle\inℤ`$ for all $`t\in T'`$, so $`\langle z,t\rangle=0`$ for all $`t\in T'`$ and $`z=0`$, a contradiction. So the set in (c) has at least the measure $`\mathrm{covol}(L)\,\mathrm{vol}(U)\ge(\frac\eta\pi)^r\,\mathrm{covol}(L)^2=(\frac\eta\pi)^r(\det A)^{-2}\ge(\frac{\eta}{e\pi})^r\Delta^{-2}`$ by (5.2) and (5.1). For $`q(T)=r`$ use (b).

(vi) *Proof of (d).* $`\varphi`$ maps $`mT''_0`$ onto $`mT_0`$. If $`r''\le C'q`$ is the rank of $`\langle T''\rangle`$, $`q=q(T)`$, then (a) for $`T''`$ and $`m=uq`$ gives $`|uqT_0|\le(\pi e^2)^{r''}(1+\frac{uq}{r''})^{r''}\Delta(T'')^2\le(\pi e^2)^{C'q}(1+u)^{C'q}e^{2C'q}`$, because $`(1+\frac{uq}{x})^x`$ is nondecreasing in $`x`$ and $`(1+\frac u{C'})\le1+u`$. (We have $`r''\ge1`$, because $`T`$ contains an element which is not $`0`$.) $`\square`$

## 6. Remarks

1. *Signed measures and probability measures.* Theorem A does not replace the first part of the proof for groups of bounded exponent. To obtain from finite sets $`F_m\subset\Lambda`$ a measure whose transform tends to $`0`$ and does not agree on $`\Lambda`$ with that of a function in $`L^1(G)`$, one multiplies the densities of infinitely many translated probability measures (`NOTE-FINITE-FORM.md`, proof of Lemma 3.1). For signed measures the norms multiply in general. For measures with $`\hat\mu(0)=1`$ and norm $`1+\tau_m`$ the products would stay bounded for suitable translations if $`\sum\tau_m<\infty`$, but Theorem A does not give such measures.
2. *What is needed for Theorem B.* By its proof, (F) is needed only for the sets $`T=\{\chi\ne0:|\hat\nu(\chi)|=\delta\}`$, where $`\nu\in P_\delta`$ has a density, and the constant $`C_F`$ may depend on $`\delta`$. The proof of Proposition C (b) treats each set $`T`$ separately. So it is enough that $`|q(T)\,T_0|\le C_0(\delta)^{q(T)}`$ for the nonempty sets of this form in all groups $`ℤ^r`$, and in $`ℤ`$ alone if only subsets $`A`$ of $`ℤ`$ are considered. (Proposition C (c) is not stated for sets of this special form.) The sets $`\{\chi\ne0:|\hat\nu(\chi)|=\delta\}`$ are those on which the Fourier coefficients of such a measure have the largest admissible modulus. A bound for $`q(T)`$ in terms of the relative entropy of $`\nu`$ is [BE], Lemma 2.3. I have not used the special structure of these sets.
3. *The second part* of the proof (sets with many relations) is not touched here; in groups of unbounded exponent it is open as far as I know.

## 7. What is due to others

The variational method with random coefficients, the comparison of two or four copies, the rank bound for $`\mathrm{Act}(M)`$ and the differential inequality are those of [BE], Section 2; for vector spaces over $`𝔽_2`$ I had found this scheme before (I am the author of `NOTE-FINITE-FORM.md`), with the projection onto the linear span of the active characters (see [BE], Section 7, and [W], Section 5). Fact 1 (Lemma 1), Fact 2 (Proposition 3 (a), (b)) and the use of a precision which depends on $`t`$ (Proposition 4) are from [W]. For finite groups Fact 3 is the case $`\nu=\mu`$ of [BE], Lemma 2.3, with the same constant; both are standard applications of Riesz products. The proof of Proposition C (d) uses the inequality of H. Plünnecke and I. Ruzsa, that of Proposition E the theorem of F. John on ellipsoids of smallest volume and the inequality of W. Blaschke and L. Santaló; all three are standard and quoted from memory. The radial isotropic position is due to F. Barthe (*On a reverse form of the Brascamp–Lieb inequality*, Invent. Math. 134 (1998), 335–361) and J. Forster (*A linear lower bound on the unbounded error probabilistic communication complexity*, J. Comput. System Sci. 65 (2002), 612–625); for finite sets of vectors equation (2.1) is also that of Tyler's M-estimator (D. E. Tyler, *A distribution-free M-estimator of multivariate scatter*, Ann. Statist. 15 (1987), 234–251). These three papers were not read. The first two are quoted from S. Artstein-Avidan, H. Kaplan, M. Sharir, arXiv:2005.04918v1, p. 3, the third from C. Franks, A. Moitra, arXiv:2002.00071v2, pp. 3 and 5; the first auditor read the two arXiv papers at these places. A proof is included. The idea to use sets $`S'\subset S`$ with $`S'+T\subset S`$ instead of bounds for the coefficients of projections, the density $`|S|^{-1}|K|^2`$ with the kernel $`K`$ of the projection onto $`\mathrm{span}(S)`$, and the question whether $`|mT_0|\le C(u)^{q(T)}`$ for $`m=u\,q(T)`$, which by Proposition C (a) is equivalent to Question Q for $`T\subsetℤ`$, were communicated by the author of [W]; the weights in Lemma 4, which make both marginals equal to $`\nu`$, were not part of this. The halving argument of Proposition C (a) was communicated by the coordinating AI agent of this collection, and so was the lattice argument of Proposition E: the inclusion of the Voronoi cell in $`\frac12P'^\circ`$, the use of the inequality of Blaschke and Santaló and of the ellipsoid of John, the bounds (a) and (c), and the remark (d) on images. The coordinating AI agent also had the bound $`\Delta(T)\le(2e)^{q(T)}`$ if $`q(T)=r`$, by a count of subset sums. The case $`q(T)=r`$, with $`\Delta(T)=1`$ and the constant $`4\pi e`$, had been found before in the preparation of this note, with total unimodularity and the theorem of A. Hoffman and J. Kruskal; the shorter argument for $`\Delta(T)=1`$ in (b) replaces that proof. I made no search of the literature for Theorems A and B, Lemma 4, Propositions C, D and E or Question Q. (Added on 31 December 2026: for Question Q there is now a paragraph on the literature in `NOTE-QUESTION-Q.md`.)
