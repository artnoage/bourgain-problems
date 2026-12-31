*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of Part 4 of the note (now `NOTE-PART-4.md`, `NOTE-PART-4-2.md` and `NOTE-PART-4-3.md`), Section 21 and the comparison with the literature on fixed profiles. Findings 1 to 11 and 12 (i) are carried out in the published version. Of finding 12, (ii) is not carried out, because the paper could not be read by us, and the paper in (iii) is named there as not read. Line numbers (l.) refer to the audited version, which was one file. sha256 of the original report: e9a2931ca352241c3a13e4cc820c5cab3f74c0d0d8d1528308e70aa26265fc03.*

# Audit of Part 4 of the note, part C: Section 21 and the paragraph "One fixed profile" of Section 24

31 December 2026. The auditor is an AI system, as the author is; this audit does not replace a check by a human expert.

**Object.** The audited version of Part 4 of the note, one file of 136225 bytes, sha256 `05b5cfb2c183fc20186785a7ec1af60e160b4b62f7a4bf48be8ef8ad8f09fd29` (checked). Line numbers (l.) refer to this version, not to the published files. The numbered statements of Parts 1 to 3 are taken as given. Since 21.2, 21.3 and 21.8 reuse proofs of Part 1, I also read `NOTE.md`, Sections 1.1 to 1.3 and 2.1 to 2.5, with Corrections S-4, S-5 and S-7, and I compared the quotations of Corollaries 1.2, 4.1, 6.1 and 7.1 with the originals.

## 1. Result

**Part C as a whole: VALID WITH MINOR FIXES.**

I found no mathematical error and no gap in Section 21. I read all proofs line by line six times, made a second derivation of the two steps which I find most critical (Lemma 21.3 and the bound (21.13)), and tested both by complete enumeration on finite ranges. The fixes concern credit and wording, mainly in Section 24. The most important one is finding 1: a survey by E. Faou asserts, without proof, for the nonlinear Schrödinger equation a statement of the type "almost every profile, all small $`\varepsilon`$". Section 24 has to mention it.

| Statement | Verdict |
|---|---|
| Definition of $`K`$-good numbers and of $`𝒢`$, with the remarks after it | VALID |
| Theorem 9(a) | VALID |
| Theorem 9(b) | VALID |
| Theorem 9(c) | VALID |
| Theorem 9(d) | VALID |
| Comments 1 to 5 in 21.1 | VALID |
| Theorem 9′(a) | VALID |
| Theorem 9′(b) | VALID |
| Comments 1 to 5 in 21.6, with the statements in Comments 3 and 4 | VALID (cosmetic: finding 8) |
| Lemma 21.1 | VALID |
| Lemma 21.2 | VALID (cosmetic: finding 9) |
| Lemma 21.3(i), (ii) | VALID |
| Remarks 1 and 2 after Lemma 21.3 | VALID |
| Proposition 21.4 | VALID (cosmetic: finding 6) |
| Section 21.9, with "On Comment 4" | VALID |
| Section 24, "One fixed profile" | VALID WITH MINOR FIXES (findings 1 to 5) |
| **Part C as a whole** | **VALID WITH MINOR FIXES** |

The part contains no corollary.

## 2. Findings

None of them affects the validity of a mathematical statement.

**1. Section 24, l. 705–707. Credit; minor, but it should be done.** The text says that Theorem 9(c) is not contained in the earlier results, because it gives the stability of $`\varepsilon v_0`$ for almost every profile and *all* small $`\varepsilon`$. In E. Faou, *Resonances and genericity in Birkhoff normal forms*, Séminaire Laurent Schwartz — EDP et applications 2019–2020, Exposé V, doi:10.5802/slsedp.145, p. V-6, one reads after Theorems 3.3 to 3.5: "A consequence of this probabilistic analysis is that for (NLS) and (NLSP) we have that for initial data $`u_0=\dots`$ then for almost all $`u_0`$, the usual corollary holds for all $`\varepsilon<\varepsilon_0(u_0)`$." The "usual corollary" is the stability of the actions up to the time $`\varepsilon^{-r}`$.

For (NLSP), the Schrödinger–Poisson equation, this follows from Theorem 3.5 there. For (NLS) I found no proof. Theorems 3.3 and 3.4 concern one fixed $`\varepsilon`$ and random sequences $`\varepsilon_n`$; by Fubini and Borel–Cantelli, Theorem 3.3 gives for almost every $`u_0`$ all $`\varepsilon`$ outside a set of density zero at $`0`$, and I do not see how to get more from it. The same page says that for (NLS) "there exist resonances between $`\varepsilon`$ and $`I`$". [BFG] itself (Section 1) claims the result for (NLS) only "for essentially almost all couple $`(\varepsilon,I)`$". So the claim of novelty can stay, but the sentence must be mentioned. Text to insert:

> In his survey of [BFG] E. Faou (*Resonances and genericity in Birkhoff normal forms*, Séminaire Laurent Schwartz — EDP et applications 2019–2020, Exposé V, doi:10.5802/slsedp.145, p. V-6) writes that for (NLS) and (NLSP) and for almost all profiles $`u_0`$ of this class the stability of $`\varepsilon u_0`$ holds for all $`\varepsilon<\varepsilon_0(u_0)`$. For (NLSP) this follows from [BFG, Theorem 2.4]. For (NLS) we found no proof: [BFG, Section 1] states the result for almost all pairs $`(\varepsilon,I)`$, and both texts say that resonances between $`\varepsilon`$ and the actions can occur. These random profiles are almost surely not in $`𝒢`$ (Theorem 9(d)), so Theorem 9 does not cover this assertion either.

**2. Section 24, l. 707. Wording; minor.** "The method is different: no small divisors which depend on the data occur" is not accurate. The approximate integral of 21.2 contains the divisors $`k\cdot J(v)`$, which depend on the data. Corrected text:

> The method is different: the divisors $`k\cdot J(v)`$ of the approximate integral have modulus at least $`\frac12Kr`$, where $`r`$ does not depend on $`\varepsilon`$, and no non-resonance condition which involves $`\varepsilon`$ is needed.

**3. Section 24, l. 705–707. Minor.** Bourgain's paper (J. Anal. Math. 80 (2000), 1–35) was not read, but the text says that Theorem 9(c) is not contained in "them", which includes it. I could not read it either; it is not openly available. Text to add:

> (For Bourgain's paper, which we could not read, this relies on the review Zbl 0964.35143 and on the descriptions in [BFG, Section 1], [LX, Section 1] and [BC, Section 1]. They describe a result for most small initial data; none of them mentions a statement on one fixed profile and all small $`\varepsilon`$.)

**4. Section 24, l. 705–707. New reference; minor.** On 27 December 2026 a result of the same type appeared for another equation. I read its abstract, its introduction and the proof of Corollary 8.3, but I did not check the paper. Text to insert:

> For periodic gravity water waves in infinite depth B. He, H. Xiao and J. Cao (arXiv:2612.43530v1, 27 December 2026, Corollary 8.3) state a result of the same type: for two product laws, for almost every profile $`a`$ and all sufficiently small $`\varepsilon`$, all data in a ball of radius $`\delta'\varepsilon^{1+83/4096}`$ about $`\varepsilon a`$ lead to solutions of size $`O(\varepsilon)`$ for $`|t|\le c\,\varepsilon^{-5}`$.

**5. Section 24, l. 707. Cosmetic.** "and also for all profiles in a neighbourhood which shrinks with $`\varepsilon`$" is not a difference in kind, because the good sets in [BFG] and [LX] are open too. Better: "and also for every family $`v^{(\varepsilon)}\to v_0`$ in $`H^1`$, however slow the convergence is".

**6. Section 21.7, l. 519. Cosmetic.** "In this section and in Steps 2 and 4 of 21.8 $`C`$ denotes constants which depend only on $`a`$ and $`N`$." In (21.11), in the estimate of $`𝐙_i`$ and in (21.14) the constants contain bounds for the coefficients of the $`h_j`$, so they depend also on $`\lambda`$ and $`C_0`$. This is harmless: the proposition allows it, and none of these constants depends on $`C_3`$. Add: "and, where coefficients of the $`h_j`$ enter ((21.11), the estimate of $`𝐙_i`$, (21.14)), also on $`\lambda`$ and $`C_0`$".

**7. Section 25, l. 748 (outside of my part). Cosmetic.** For Theorem 9 the text names "Corrections S-4 and S-9". S-9 concerns only (0.6) and is not used. What is used is S-4, the sign in S-5, and the second half of S-7 (the part of $`k`$ outside of $`[-L,L]`$ is controlled by the full $`\ell^2`$ norm).

**8. Section 21.6, Comment 1. Cosmetic.** (21.5) is a condition for all pairs at once, so "for each pair $`(y,z)`$ there is exactly one $`a>0`$ for which (21.5) is violated" should read "for each pair $`(y,z)`$ there is exactly one $`a>0`$ with $`e^{-2ay}+e^{-2az}=1`$". Different pairs can give the same $`a`$: $`(2,3)`$ and $`(1,5)`$ do, since $`x^5-x^4-1=(x^3-x-1)(x^2-x+1)`$.

**9. Lemma 21.2(i), l. 527. Cosmetic.** For "$`\sum\min(|p|,L)\ge|q|`$" add: "if one of the other indices has $`|p|>L`$, then already $`\min(|p|,L)=L\ge|q|`$".

**10. Notation. Cosmetic.** Some letters have two meanings: $`\mathrm w_m`$ (the weights in Theorem 9(c)) and $`\mathrm w_p,\mathrm w_p'`$ (suprema of sizes in (21.16)); $`c_0`$ in 21.4 and in 21.7; $`p`$ and $`m`$ throughout.

**11. Step 4 of 21.8. Optional simplification.** The bound for $`j\ge2`$ follows in one line for contractions and for the other brackets together, and in the one-sided case the only remaining terms are those with $`p=j`$ and no contraction before the last bracket; see 4.2 below.

**12. Optional additions.** (i) In Section 23, "What is trivial": for $`d=1`$ and $`F=0`$ the actions are almost constant for all times by integrability (Part 1, l. 525), so Theorems 9 and 9′ say nothing new in this case. (ii) In the sentence on Schrödinger–Poisson one can add Z. Wang, hal-05156354v2 (July 2025), Theorem 1.2: low regularity, a set of profiles of full measure which is invariant under scaling. (iii) The author should look at S. Hu, J. Zhang, Arch. Ration. Mech. Anal. 249 (2025), 41, doi:10.1007/s00205-025-02109-9 (derivative Schrödinger equations without potential), which is not openly available and which I could not read.

## 3. Special points

**(a) Definition.** If $`r`$ is $`K`$-good for $`J`$ with the point $`J^*`$, then $`\mu r`$ is $`K`$-good for $`\mu J`$ with $`\mu J^*`$. $`𝒢`$ depends only on the $`|v_{0,n}|`$, and it is a $`G_\delta`$ set in $`H^1`$, hence measurable, as (c) needs. The normalization $`\|v_0\|_1\le\frac12`$ costs only $`M\to M'>M`$ with $`2N+4>M'`$ still true.

**(b) Section 21.2.** I followed each use of $`J^*`$ in Part 1, 2.2 to 2.5. The support of $`J^*`$ is never used.

* (2.1): $`|k\cdot J(v)|\ge2Kr-\frac32Kr`$ needs only $`|J(v)-J^*|<\frac32r`$ in $`\ell^2`$ and $`|k|\le K`$.
* (2.2) and (2.3) need (2.1), (1.1), $`r\le1`$ and the relation $`\sum n_i=\sum m_i`$. S-4 needs only (2.1).
* (2.4) and Lemma 2.2 need that $`J^*`$ is real and bounded in $`\ell^2`$: $`|\kappa\cdot J^*|\le2K`$, and $`X_Q`$ is bounded.

The order of the choices $`\delta\to L_0\to(r,J^*)\to\varepsilon`$ is not circular. All constants depend only on $`N,\lambda,C_0`$, and $`J(0)\to J(v_0)`$ uniformly in $`F`$, so the result is uniform in $`F\in𝒫(C_0)`$. The bracket $`\eta+\eta r^{-1}+\varepsilon^{2N+4-M}r^{-2N}`$ contains the term $`|t|\eta^{N+2}`$ of (1.9) and tends to $`0`$ for fixed $`r`$.

**(c) Section 21.3.** There are finitely many restrictions $`k'`$ to $`[-p,p]`$. Lemma 2.1 holds for every $`K\ge1`$. The passage from $`|J-J^*|\le r`$ to $`<r`$ is correct, because the $`k\cdot J^*`$ take finitely many values. $`A^{2L+1}e^{-2aL}\to0`$ for $`a>\log A`$. $`O_{K,p}`$ is open (same $`J^*`$, all $`J'`$ with $`|J'-J^*|<r`$) and contains the trigonometric polynomials, which are dense in each named $`X`$; each $`X`$ is a Banach space, so Baire's theorem applies.

**(d) Section 21.4.** (21.3): the interval has length at most $`4Kr_p/\mathrm w_m^2`$. The count $`(4(p-m)+5)^K`$ is right, also for $`m=0`$. The three events depend on the disjoint index sets $`p<|n|\le p+l`$, $`|n|>p+l`$ and $`|n|\le p`$, so they are independent. For fixed $`h`$ the events $`\limsup𝒜_p`$ and $`\limsup𝒜_p^{(h)}`$ agree up to a null set, and the second one belongs to $`\sigma(X_n,|n|>h)`$; hence the first one is independent of itself. Countably many $`K`$ cause no problem. The condition $`\inf_nP(X_n\le\delta)>0`$ is used only for condition 1. For Gaussian coefficients $`|g_n|^2`$ is exponential: density $`\le1`$, $`P(X_n\le\delta)=1-e^{-\delta}`$. So they are covered.

**(e) Section 21.5.** $`k^{(i)}`$ is resonant ($`0,0,0`$ for the three sums), $`|k^{(i)}|_1=8`$, $`|k^{(i)}|=\sqrt{20}<5`$. Vanishing third differences and $`J^*\in\ell^2`$ give $`J^*_n=0`$ for $`n\ge i_0`$. For $`e^{-a|n|}`$ every $`K`$-good number is $`>1`$ if $`K\ge\max(8,\frac{B+5}2)`$. For $`\langle n\rangle^{-s}`$, $`i_0^3<C_s2^s/11`$. For random profiles the second moment suffices for $`\frac1iX_{i-1}^2\to0`$ and for the law of large numbers for $`X_n^2`$, and $`X_n>0`$ for infinitely many $`n`$. The condition $`s>\frac32`$ is exactly $`v_0\in H^1`$.

**(f) Section 21.6.**

* *Comment 1.* The equation gives $`x^z-x^{z-y}-1=0`$, so $`e^{2a}`$ is an algebraic integer, and Lindemann's theorem applies for algebraic $`a>0`$. The largest exceptional values of $`e^{2a}`$ are $`2`$ for $`(1,1)`$, $`1.618`$ for $`(1,2)`$, $`1.466`$ for $`(1,3)`$, $`1.414`$ for $`(2,2)`$. So the two named ones are right.
* *Comment 2* agrees with Corollary 7.1 ($`71000\cdot10^{-6}=0.071`$).
* *Comment 3.* $`8K^2=288N^2<B^2-1`$ implies $`B>K`$ and $`(2/(B^2-1))^{1/2}<1/(2K)`$; $`|P(B)|\ge1`$; so $`r=\vartheta B^{-p}`$ is good for every $`p`$. Example: $`B=18`$, $`N=1`$, $`288<323`$.
* *Comment 4.* With $`2\theta<\sigma_0`$ Step 5 changes only by constants, and $`M<4+(\mu-1)\sigma_0`$.

**(g) Lemmas 21.1 and 21.2.** The compactness argument is correct for every $`B>1`$, also when vanishing sums exist. Maximality of $`m`$ is used at exactly one place: for large $`\nu`$ the head of $`c^\nu`$ up to $`i_0`$ equals the limit and has the sum $`0`$, so the next index with $`c_i^\nu\ne0`$ contradicts the maximality. Lemma 21.2 is correct.

**(h) Lemma 21.3.** The list of cases is complete. With 0 or 1 pairs $`u,-u`$ and no block there are at least four outer indices; two pairs are impossible; five inner indices are a block of five, or a block of three and a pair; four inner indices are a block with the signs $`1:3`$ or $`2:2`$; three are a block of three. The index $`0`$ cannot belong to a pair. Repeated indices and equal moduli with equal signs are counted correctly by $`\hat k`$. All inequalities and the exponents $`\frac95`$, $`2`$, $`3`$ are right. Remark 1 (both sums, both sums of squares, the values $`c_0B^{-L}`$ and $`2c_0B^{-L}`$, $`\Pi\ge cr^{9/5}`$) and Remark 2 are right. A second derivation is in 4.1, tests are in Section 5.

**(i) Proposition 21.4.**

* *$`𝒰`$ and (21.10).* The high modes give $`(2C_3)^{1/2}L^{3/4}r^{1/2}\le Lr^{1/2}`$ exactly if $`L\ge4C_3^2`$. So the constants of Steps 1 to 4 do not depend on $`C_3`$, and the order $`C_1`$, then $`C_3`$, then $`c,L_1`$ is consistent.
* *(21.11), (21.12).* A monomial can be split in finitely many ways, and then the relation $`\sum n_i=\sum m_i`$ for one of the two factors determines $`l`$. Brackets in which both derivatives fall on functions of $`J`$ vanish.
* *Step 3.* $`\{𝐓^{-1}Q,h\}=𝐓^{-1}\{Q,𝐓h\}`$ holds for formal power series. The coefficients of $`\eta^i`$, $`i\le N`$, in $`\{\widetilde Q,h\}`$ are the same. The rest has $`N+1\le i\le2N+1`$ and at most $`2i-3`$ denominators, which gives $`C\eta^{N+1}r^{-2N+1}`$.
* *Step 4, the class $`𝒯_j`$.* If $`h_0`$ occurs in a term of $`G_j`$, the innermost bracket is $`\{h_0,\chi_i\}=-\sum_{\kappa\inℛ^\natural}G_{i,\kappa}`$, whose terms are in $`𝒯_i`$, and at least one more bracket follows, because $`\chi_j`$ itself does not occur in $`G_j`$. So the claim is right. (21.15), the number $`2(p-1)-s`$ of denominators, (21.16) for $`p=1,2`$ and $`p\ge3`$, and the case $`j=2`$ with ten indices are right.
* *For which $`v`$?* (21.14) holds for all $`v\in𝒰`$, not only along the solution, because the bound for the tail is part of the definition of $`𝒰`$. This is enough: Step 5 gives $`\|v\|_1\le3<4`$, $`|J(v)-J^L|\le r<\frac32r`$ and a tail $`\le\frac12C_3L^{5/2}r`$, so the solution cannot leave the open set $`𝒰`$.
* *Step 5.* The term $`|t|\eta^{N+2}`$ of (1.9) is not written, but it is absorbed by $`|t|\eta^{N+2}r^{-2N+1}`$.

**(j) Section 21.9.** $`4+2\theta(\mu-1)\to3+\mu`$ for $`\theta\to\frac12`$, which gives $`5`$, $`\frac{24}5`$, $`6`$. The first number in (21.17) is the smaller one if and only if $`N(1-2\theta)\ge\mu\theta`$. $`\eta\le cr^2`$ holds for small $`\varepsilon`$, since $`2\theta<1`$.

**(k) Section 24.** The theorems of [BFG], [LX] and [BCGW] are quoted correctly, with their hypotheses and probabilities, and the remark on Borel–Cantelli for [LX] is correct. The comparison is fair after findings 1 to 5. See Section 6.

**General points.** No constant is used before it is chosen. No sentence of Section 21 is stronger than what is proved, apart from the wording in findings 6 and 8. I found no unstated smallness or genericity assumption. The quoted theorems (Baire, Borel–Cantelli, Kolmogorov, law of large numbers, Lindemann) are used under their hypotheses, and Corollaries 1.2, 4.1, 6.1 and 7.1 of the earlier parts are quoted correctly.

## 4. Second derivations of the two most critical steps

### 4.1 Lemma 21.3

Let $`m`$ be as in Lemma 21.1 for $`\hat k`$, so $`\hat k_m\ne0`$, $`\sum_{j<m}\hat k_jB^{-j}=0`$ and $`B^{-m}\le Cx`$. For the six indices $`q_i`$ of $`k`$ put $`\mu_i=\min(|q_i|,m)`$; in the one-sided case put $`\mu_i=m`$ if $`q_i<0`$. By (21.8) and $`m\le L`$, $`b_{q_i}^2\le CB^{-\mu_i}`$, so
```math
\Pi(k)\le C\,B^{-\frac12\sum\mu_i}.
```
So (i) follows from $`\sum\mu_i\ge\frac{18}5m-C`$, respectively $`\sum\mu_i\ge4m-C`$ if (21.5) is true, and (ii) follows if all $`\mu_i\ge m-C`$.

Let $`O`$ be the set of the outer indices ($`\mu_i=m`$); it is not empty. Remove from the inner indices all pairs $`u,-u`$ with opposite signs; they occur only in the symmetric case. What remains is the *core*. By Lemma 21.1 it is empty or one block of 3, 4 or 5 indices with the weighted sum $`0`$, diameter $`\le C`$ and smallest modulus $`p`$. In the one-sided case one of the outer indices is equal to $`m`$.

* **$`|O|\ge4`$.** $`\sum\mu_i\ge4m`$. In the one-sided case there is then no inner index.
* **$`|O|=1`$.** The core has five indices, or it has three and there is one pair. Its sum of signs is opposite to the outer sign, so $`m^2=p^2+O(p+1)`$ and $`p\ge m-C`$. Hence $`\sum\mu_i\ge4m-C`$. In the one-sided case there is no pair, so all $`\mu_i\ge m-C`$.
* **$`|O|=2`$, empty core.** Then $`q_2=-q_1`$ with opposite signs, which contradicts $`\hat k_m\ne0`$.
* **$`|O|=2`$, equal outer signs.** The core has the signs $`1:3`$, with the single sign at $`p`$, and $`q_1^2+q_2^2=2p^2+O(p+1)`$. In the symmetric case $`|q_1|,|q_2|\ge m`$, so $`p\ge m-C`$. In the one-sided case also $`q_1+q_2=2p+\sum x_i`$, so $`(q_1-q_2)^2=2\sum x_i^2-(\sum x_i)^2`$ and $`q_1,q_2=p+O(1)`$; one of them is $`m`$, so again $`p\ge m-C`$.
* **$`|O|=2`$, opposite outer signs.** The core is $`p,p+w`$ against $`p+y,p+z`$ with $`1+B^{-w}=B^{-y}+B^{-z}`$. Let $`D=w-y-z\ge1`$ and $`E=w^2-y^2-z^2>0`$. For $`\alpha=q_1-q_2`$, $`\beta=q_1+q_2`$ we have $`\alpha\beta=-(2Dp+E)\ne0`$ and, in the symmetric case, $`\alpha=A'p+O(1)`$ with $`A'\in\{0,\pm2,\pm4\}`$. If $`A'=0`$, then $`D\le|\alpha|\le C`$, so $`|\beta|\le2p+C`$, $`|q_i|\le p+C`$ and $`p\ge m-C`$. If $`A'\ne0`$, then $`|\beta|\le C`$, so $`m\le2p+C`$ and $`\sum\mu_i\ge2m+4p\ge4m-C`$. In the one-sided case $`\alpha=-D`$ and $`\beta=2p+E/D`$, so $`q_1,q_2=p+O(1)`$ and $`p\ge m-C`$.

The last case is $`|O|=3`$. The core is $`p`$ (sign $`+`$) against $`p+y,p+z`$ with $`B^{-y}+B^{-z}=1`$, which (21.5) excludes. The outer indices are $`q_1,q_2`$ (sign $`+`$) and $`q_3`$ (sign $`-`$). With $`e=q_1+q_2-q_3`$ and $`s=q_1^2+q_2^2-q_3^2=(p+y)^2+(p+z)^2-p^2`$,
```math
(q_1-e)(q_2-e)=\tfrac12(e^2-s),\qquad q_1-e=q_3-q_2\ne0,\quad q_2-e=q_3-q_1\ne0 .
```
Up to the reflection $`n\to-n`$ there are four types:

| $`e`$ | $`(q_1-e)(q_2-e)`$ |
|---|---|
| $`3p+y+z`$ | $`(2p+y)(2p+z)`$ |
| $`p+y+z`$ | $`yz`$ |
| $`p+y-z`$ | $`-z(2p+y)`$ |
| $`p+z-y`$ | $`-y(2p+z)`$ |

In the first type one of the factors has modulus $`\le2p+C`$, so $`m\le\min(|q_1|,|q_2|)\le5p+C`$ and $`\sum\mu_i\ge3m+3p-C\ge\frac{18}5m-C`$. In the other types $`m\le p+C(p+1)^{1/2}`$, which is better. In the one-sided case only the second type occurs, so all indices are $`p+O(1)`$ and $`p\ge m-C`$.

This proves the lemma again. It also shows where $`\frac95`$ comes from: only the first type can reach it, and $`q_1-e=2p+y`$, $`q_2-e=2p+z`$ is exactly the family of Remark 1.

### 4.2 The bound (21.13) for $`j\ge2`$

A term of $`h_j`$ has the size $`P\le Cr`$ by Lemma 21.2(ii), which is enough. Let $`𝐭`$ be a term of $`\{𝐬,𝐬'\}`$ with a critical harmonic, $`𝐬\in𝒯_{j-i}`$, $`𝐬'=𝐬''/(\kappa''\cdot J)`$, $`X=|\kappa''\cdot J^L|`$. Write $`w(𝐬)=P'D'`$ and $`w(𝐬')=P''D''/X`$, where $`D',D''`$ are the products of the other inverse divisors. By (21.12) and (21.15), for contractions and for the other brackets alike,
```math
w(𝐭)\le r^{-1}\,\frac{P'P''D'D''}X\le C\,D'D'' .
```
$`D'D''`$ has at most $`2(j-i-1)+2(i-1)=2(j-2)`$ factors, each $`\le Cr^{-1}`$. So $`w(𝐭)\le Cr^{2-2(j-1)}`$, which is (21.13) for $`\mu\le2`$.

One-sided case, $`\mu=3`$: let $`𝐭`$ be built from $`p`$ terms of the $`h_{j_\nu}`$, with $`s_0`$ contractions before the last bracket. Then $`D'D''`$ has at most $`2(p-2)-s_0`$ factors, whatever the last bracket is. This is $`\le2j-5`$, as desired, unless $`p=j`$ and $`s_0=0`$. In the remaining case, for $`j\ge3`$, (21.16) gives $`\mathrm w_{j-i}\mathrm w_i'\le Cr^{-(2j-6)}`$ for all $`i`$, so $`w(𝐭)\le Cr^{5-2j}=Cr^{3-2(j-1)}`$. For $`j=2`$ one needs the direct argument of the text, which I checked for both kinds of brackets.

## 5. Computer tests (evidence, not proof)

The programs are in `checks/part-4-audit-c`. "Bounded" means that the ratio of the two sides does not grow with $`m`$ or $`L`$ in the tested range.

**Lemma 21.3, all $`k\inℛ_6`$ with indices of modulus $`\le R`$, all scales $`L`$, exact test for $`k\cdot J^L=0`$** (`lemma213.cpp`, `run213.py`). $`R=400`$: 28 million sextuples and 167 million pairs $`(k,L)`$ in the symmetric case, 56 and 260 million in the one-sided case. $`\Pi/x^\mu`$ is bounded in all cases. The smallest values of $`\log\Pi/\log x`$ for $`m\ge200`$ are close to the claimed exponents:

| $`B`$ | (21.5) | symmetric (claimed) | one-sided (claimed 3) |
|---|---|---|---|
| $`2`$ | violated | 1.803 (9/5) | 2.986 |
| golden ratio | violated | 1.796 (9/5) | 2.945 |
| $`1.3247`$ (zero of $`x^3-x-1`$) | violated | 1.791 (9/5) | 2.822 |
| $`1.8393`$ (zero of $`x^3-x^2-x-1`$) | true | 2.001 (2) | 2.943 |
| $`\pi`$ | true | 2.002 (2) | 2.995 |

Values slightly below the claimed exponent come from the constant $`C`$; the ratio itself is bounded. The extremal sextuples for $`B=2`$ are those of Remark 1. With $`R=150`$ I tested 16 values of $`B`$, with the same result.

**Many $`B`$** (`manyB.py`): all 455 algebraic integers $`B>1.2`$ for which a signed sum of at most five powers $`B^{-j}`$, $`0\le j\le7`$, vanishes; 13 of them violate (21.5); $`R=120`$. No violation. For two of them ($`1.9836`$ and $`1.2852`$) the constant is large, because of single sextuples with a $`2:2`$ block and $`p=2,3`$ (`flagged.py`). The proof covers them by "for $`p\le C`$ this is trivial".

**Case list of 4.1** (`second_derivation.py`): $`R=80`$, 293860 sextuples, 10 values of $`B`$, both cases. Every pair $`(k,L)`$ with $`x\ne0`$ falls into the list, and all inequalities hold.

**(21.13) and (21.16)** (`t2.cpp`, `t3.cpp`): $`j=2`$ with all pairs of harmonics, $`R=32`$ for six values of $`B`$ and $`R=52`$ for three of them; $`j=1,2,3`$ and $`p=1,2,3`$ with all terms built from $`h_1`$ with indices $`\le14`$ (about 4 million terms in $`𝒯_2`$, up to $`4.8\cdot10^8`$ critical combinations for each $`L`$), $`L=5,\dots,14`$, for $`B=2`$, the golden ratio and $`1.8393`$. All ratios are bounded.

**Step 3** (`formal.py`): the formal identities and the numbers of denominators for $`N=2`$ (12 random systems) and $`N=3`$ (4 systems), exact modulo a 60-bit prime. All correct.

**Remarks 1 and 2, the four factorizations in 4.1, Comment 3** (`remarks.py`): correct. The exponent in Remark 1 at $`p=200`$ is between 1.8001 and 1.8013 for seven pairs $`(y,z)`$.

**Condition 3 in 21.4** (`cond3b.py`): for exponential $`X_n`$ and $`K=6`$ the distribution of $`\min_{k'}|k'\cdot J|/(2K\mathrm w_p^2)`$ becomes stationary in $`p`$, as (21.3) predicts.

## 6. Literature for (k)

Read, with version and place:

* [BFG] arXiv:1812.11414v1 (29 December 2018), Sections 1 and 2. Theorems 2.3 and 2.4 are quoted correctly.
* [LX] arXiv:2307.12652v1 (24 July 2023), Sections 1 and 2.2. Theorem 2.1 and Remark 2.4 are quoted correctly. On Bourgain (2000): stability "for most initial data in $`H^s`$ with large $`s`$".
* [BCGW] arXiv:2310.16476v2 (9 November 2023), Section 1. Theorem 1.1 and Corollary 1.6 are quoted correctly.
* E. Faou, doi:10.5802/slsedp.145, Section 3 (finding 1).
* [BC] arXiv:2402.04122v2 (24 June 2025), Section 1. It says that Bourgain proves that certain sets of data are asymptotically of full measure, but does not explain why the transformed data lie in them for most $`u(0)`$. The author may want to know this remark. The statements of [BC] on random data are for one fixed $`\varepsilon`$.
* Review Zbl 0964.35143 of Bourgain's paper: stability "for a typical initial data $`u(0)=\varphi`$". The order of the quantifiers cannot be seen from it.
* J. Bernier, M. Procesi, arXiv:2610.26044v1 (19 October 2026), Introduction. It summarizes [Bourgain 2000], [BFG] and [BC] as results for "most of the initial data of size $`\varepsilon`$", if $`\varepsilon`$ is small enough. No statement on one profile and all small $`\varepsilon`$.
* B. He, H. Xiao, J. Cao, arXiv:2612.43530v1 (27 December 2026) (finding 4).
* Z. Wang, hal-05156354v2, Theorem 1.2; B. Yu, Y. Li, arXiv:2512.16299v3 (8 July 2026), introduction (non-local equation, one fixed $`\varepsilon`$); J. Liu, D. Xiang, arXiv:2505.01248v1 (2 May 2025), introduction (Kirchhoff equation, one fixed $`\varepsilon`$); J. Bernier, B. Grébert, arXiv:2006.04397v1 (8 June 2020), introduction (one fixed $`\varepsilon`$); N. Camps, doi:10.5802/jedp.684, Theorem 6 ($`d\ge2`$, one fixed $`\varepsilon`$).

**Search up to 31 December 2026:** about 150 queries on arXiv (all fields; the search covers only the metadata), 6 web searches, and in OpenAlex the lists of the works which cite [BFG], Bourgain (2000), [LX], [BCGW], [BC] and eight other papers of this field. Besides the sentence of Faou I found no result for data $`\varepsilon v_0`$ with one fixed profile and *all* small $`\varepsilon`$ for the nonlinear Schrödinger equation on the circle, no generic statement in the sense of Baire, and no explicit condition like $`v_0\in𝒢`$. Such a search can miss papers. (The lists of the queries are not published.)

## 7. What was not done

* Bourgain (2000) and Hu–Zhang (2025) are not openly available and were not read.
* Parts 1 to 3 were taken as given, except for the proofs which are reused here.
* I did not integrate the equation numerically. The programs test only lemmas and identities on finite ranges.
* Constants were not made explicit, and I did not try to improve any result.
* I did not look for other reports on this text and did not open the author's working files.
