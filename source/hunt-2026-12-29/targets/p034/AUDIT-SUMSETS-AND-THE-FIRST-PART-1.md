*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-SUMSETS-AND-THE-FIRST-PART.md`: Sections 0 to 4 and 7, that is, Theorem A with Corollary A1, Theorem B, the tools, and the credits. The verdict is VALID WITH MINOR FIXES (wording only): no gap and no error in a proof. W1, W4, W7, W9 and W10 are carried out in the published version, and W2 is mentioned there after the proof of Lemma 4; W3, W5, W6, W8 and W11 are remarks that need no change. Section 5 contains a second derivation of Lemma 4 with a better constant, written with knowledge of the text. The programs and their outputs are in `checks/sumsets-1/`. sha256 of the original report: 168f3dc43602b8d12e44610df783926d93c0e95f068b6c8925c4f1bcc1b725a3.*

# Audit 1 of `NOTE-SUMSETS-AND-THE-FIRST-PART.md` ([SF]), Sections 0 to 4 and 7

Written by an AI agent on 31 December 2026, 09:54 to 11:05 UTC. No human has checked this report.

**Object.** The audited versions of three notes, with size and sha256:
[SF] 47667 bytes, 8f7defb98d6fb57968c4835ac29be70098e93145c878d01f9e85fc92bfa6db3b;
[W] = `NOTE-WHERE-THE-METHOD-STOPS-FOR-Z.md`, 45134 bytes, 6a53ba3d3659477644a4617f867ad6002585475631466f2648ddf3a030f2f41e;
[CQ] = `NOTE-LIFTED-RANDOM-SETS.md`, 3809 bytes, 41bec1d17f6e58fa67123ad050d8f9c97f5087bd47f3ae64f1d95cf18ea2e668.

**What I did.** Every line of [SF], Sections 0 to 4 and 7, was derived again. The statements of all three texts were read. For the quotations I read, at commit c77a0744c7a9f665856cefb3f298b4e9970be5db of the public repository, `NOTE-BOUNDED-EXPONENT.md` ([BE]), Sections 0, 1, 2 and 7, `NOTE-FINITE-FORM.md` ([FF]), Sections 0, 1 and the proof of Lemma 3.1, `NOTE-GROUPS-WITH-TORSION-OF-BOUNDED-RANK.md`, Sections 0 and 1, and [W], Sections 0 to 5. I did not see any other report on this text.

## 1. Verdicts

| Statement | Verdict |
|---|---|
| Section 0: (0.1), (0.2), (0.4), the properties of $`F`$ | VALID |
| Theorem A | VALID |
| Corollary A1, and the duality statement in parentheses after it | VALID |
| Fact 1 | VALID |
| Fact 2 | VALID |
| Fact 3 | VALID |
| Lemma 4 | VALID |
| Theorem B | VALID (a conditional theorem; its text should say how far it is conditional, see W1) |
| Remark after the proof of Theorem B | VALID |
| Section 1: the text around Question Q, without Propositions C, D, E | VALID |
| Section 7 (credits) | VALID (one reference can be completed, see W10) |
| **My part as a whole** | **VALID WITH MINOR FIXES** (wording only) |

There is no gap and no error in a proof. No constant is used before it is chosen, and no constant depends on something it must not depend on. One sentence should be added (W1); W4, W7 and W10 are suggestions; the other points are remarks which need no change.

In short: Theorem A is unconditional, but it is not a statement on the question of Pigno and Saeki. Theorem B is on that question, but it is conditional for every set $`A`$. The text answers nothing for $`ℤ`$, and it says so.

## 2. Findings

### W1. The hypothesis (F) is not known for a single torsion-free group $`\ne\{0\}`$ (should be added; wording, not an error)

*Place:* "In plain words" (2); the paragraph after Theorem B; "What is a question".

*What is missing.* The text proves: positive answer to Question Q $`\Rightarrow`$ (F) $`\Rightarrow`$ first part. It does not say that (F) is open for every torsion-free group $`\Gamma\ne\{0\}`$, and that it is one and the same question for all of them. A reader who sees only Theorem B may think that it covers some groups. In fact, for torsion-free $`\Gamma\ne\{0\}`$:

```math
\Gamma\text{ has (F)}\iffℤ\text{ has (F)}\iff\text{Question Q has a positive answer.}
```

*Proof.* Let $`\Gamma`$ have (F) with the constant $`C_F`$, and let $`ℤ\congℤ\gamma\subset\Gamma`$ for some $`\gamma\ne0`$. Let $`T\subsetℤ`$ be finite, $`q(T)\ge1`$, $`c\in(0,1)`$, and let $`S'\subset S\subset\Gamma`$ be as in (1.1). Let $`S_j`$ be the parts of $`S`$ in the cosets of $`ℤ`$ and $`S'_j=S'\cap S_j`$. As $`T\subsetℤ`$, $`S'_j+T\subset S_j`$. As $`\sum|S'_j|\ge(1-c)\sum|S_j|`$, there is $`j`$ with $`S_j\ne\emptyset`$ and $`|S_j'|\ge(1-c)|S_j|>0`$. A translate of this pair lies in $`ℤ`$; so $`ℤ`$ has (F) with the same constant. For $`c=\frac12`$, $`L=C_F\log4`$, Proposition C (d) gives $`|q(T)T_0|\le(4^{C_F+1})^{q(T)}`$. The converse is Proposition C (c) and (b). $`\square`$ (I checked the proofs of (b), (c), (d) for this purpose; they are correct.)

[W], Section 4, says of its conditional Propositions 4 and 5 that the author cannot verify their hypotheses for any class of sets that is not covered by other results. [SF] should say the same of Theorem B. (By Section 6, Remark 2, a weaker hypothesis is enough, for the sets $`\mathrm{Act}(M)`$ only. This is right, but no set $`A`$ is given for which it is known, either.)

*Suggested text*, after "This is the first part of the proof in [BE], with a probability measure, under the hypothesis (F).":

> At present I do not know the property (F) for any torsion-free group $`\Gamma\ne\{0\}`$. For each of these groups it is equivalent to a positive answer to Question Q below: if $`\Gamma`$ has (F), then so has $`ℤ\subset\Gamma`$ with the same constant (divide $`S`$ and $`S'`$ into their parts in the cosets of $`ℤ`$ and choose a coset in which $`|S'_j|\ge(1-c)|S_j|>0`$), and Proposition C (d) with $`c=\frac12`$ gives the inequality of Question Q; the converse is Proposition C (c), (b). So Theorem B is a conditional statement for every set $`A`$.

And at the end of (2) in "In plain words":

> I do not know (F) for any torsion-free group except $`\{0\}`$; for each of them it is equivalent to a positive answer to the question below.

### W4. What is not obvious in Theorem A (suggested addition)

*Place:* after Corollary A1. The text does not say which part of the conclusion is trivial, and it does not name the place at which positivity is lost. Suggested text (every statement in it is proved in Section 3 (a) below):

> *Remark.* A unit mass, multiplied by $`\delta`$, gives $`N^\pm_\delta(A)\ge\delta`$; so Theorem A is of interest only for $`\delta<\kappa/16`$. The measure $`\bar p\,dx/\|p\|_1`$ gives for a typical $`p`$ only the order $`d^{-1/2}`$ (for the least $`d`$ in (0.3)). If $`C_A`$ contains a polynomial with small coefficients whose maximum norm is comparable to its norm in $`L^2`$, as for $`A=\{1,\dots,n\}\subsetℤ`$ with large $`n`$, then the conclusion is simple, even for probability measures. Theorem A does not suppose that there is such a polynomial. A hypothesis is necessary, since $`N^\pm_\delta(A)\le\delta S(A)`$ if $`A`$ is a Sidon set with the constant $`S(A)`$. In the proof positivity is lost only in the definition of $`\mu_M`$ in Step 3; $`\nu_M`$ and $`\nu_M*\sigma_M`$ are probability measures.

### W7. A sentence in "In plain words" (1) (optional; very minor)

"cannot be approximated uniformly by trigonometric polynomials unless the sum of the moduli of their coefficients is large": what is proved is a statement for one fixed error, $`\kappa/32`$. Better: "cannot be approximated uniformly up to a certain small error, which does not depend on $`\delta`$, by trigonometric polynomials unless the sum of the moduli of their coefficients is large".

### W10. The credit for (2.1) (optional)

The attribution to Forster and Barthe is right, and the references can be given. S. Artstein-Avidan, H. Kaplan, M. Sharir, arXiv:2005.04918v1 (11 May 2020), p. 3, say that Barthe was earlier: F. Barthe, On a reverse form of the Brascamp–Lieb inequality, Invent. Math. 134 (1998), 335–361; J. Forster, A linear lower bound on the unbounded error probabilistic communication complexity, J. Comput. System Sci. 65 (2002), 612–625. The same equation, for finite sets of vectors, defines an older object in statistics, Tyler's M-estimator: D. E. Tyler, A distribution-free M-estimator of multivariate scatter, Ann. Statist. 15 (1987), 234–251. This is stated in C. Franks, A. Moitra, arXiv:2002.00071v2 (14 February 2020), pp. 3 and 5; they also quote from Tyler's paper that the solution exists if every $`k`$-dimensional subspace contains fewer than $`kn/p`$ of the $`n`$ vectors in dimension $`p`$. I read the two arXiv papers at these places, not the papers of Barthe, Forster and Tyler. Suggested: "The radial isotropic position is due to F. Barthe (1998) and J. Forster (2002); equation (2.1) is also that of Tyler's M-estimator (1987)."

### Remarks which need no change

**W2 (Lemma 4 holds with the constant 1).** One application of the Cauchy–Schwarz inequality instead of two gives $`\|\Pi_Ta\|^2\le c+\iint k\,\overline{a(x)}a(x')\,d\nu\,d\nu`$; see Section 5. The factor 2 in (4.1) is then not needed, and for $`c=0`$ the inequality has the same form as (2.5) of [BE]. Nothing depends on this.

**W3 (connectedness cannot be omitted in Lemma 4).** Let $`\Gamma=ℤ/2`$, $`S=S'=T=\Gamma`$, $`\nu(\{1\})=p`$ with $`0<p<\frac14`$, and let $`a`$ be the indicator function of the point $`1`$. Then $`\Pi_Ta=a`$, and the lemma would say $`p\le2c+2k(1,1)p^2\le2c+4p^2`$ for every $`c\in(0,1)`$, that is, $`p\ge\frac14`$. The step which fails is the existence of the weights: the image of $`\nu`$ in $`ℂ^2`$ has an atom of mass $`1-p>\frac12`$.

**W5 ($`\kappa`$ close to $`1`$).** Let $`p_g=\sum g_aa`$. For fixed $`s>\frac12`$, (0.3) and Slepian's lemma give $`F(s)\ge(s-(2s)^{1/2}-o(1))\,d`$ for $`d\to\infty`$: if $`\theta\in(0,1)`$, there are at least $`1/|\{X>\theta d\}|`$ points for which the correlations of the variables $`\mathrm{Re}\,p_g(x_i)`$ are at most $`\theta`$; so $`-\log|\{X>\theta d\}|\le\frac d{2(1-\theta)}(1+o(1))`$, and one optimises over $`\theta`$. The number $`s-(2s)^{1/2}`$ is positive for $`s>2`$. So the hypothesis of Theorem A cannot hold for large $`d`$ if $`6\kappa^2-(12\kappa^2)^{1/2}>\beta_0`$, and that of Theorem B cannot hold for large $`d`$ if $`3\kappa^2-(6\kappa^2)^{1/2}>\beta_0`$; with the small numbers $`\beta_0`$ of the proofs this is the case as soon as $`\kappa`$ is a little larger than $`3^{-1/2}`$ resp. $`(2/3)^{1/2}`$. The theorems are true for all $`\kappa\in(0,1]`$, but for $`\kappa`$ near $`1`$ and large $`d`$ they say nothing.

**W6 ($`d`$ is never close to $`1`$).** $`𝔼\|\sum g_aa\|_\infty\ge𝔼|\sum g_a|=(\pi/2)^{1/2}|A|^{1/2}`$; so (0.3) forces $`d\ge\pi/2`$.

**W8.** The measure of Theorem A is real, $`\mu(G)=0`$ and $`|\hat\mu|\le\delta/2`$. So Corollary A1 holds with $`\kappa/(16\delta)`$.

**W9.** In (0.1) $`f`$ should be, for instance, bounded and measurable; only continuous $`f`$ are used. In the Remark after Theorem B $`L`$ should be positive.

**W11 (the summand 1 in the hypothesis of Theorem A).** In Theorem B the hypothesis is $`F(3\kappa^2)\le\beta_0d`$, in Theorem A $`F(6\kappa^2)+1\le\beta_0d`$. The summand 1 can be omitted if $`\beta_0`$ is replaced by a smaller number which depends only on $`\kappa,\delta`$. Put $`s=6\kappa^2`$. If $`d\ge2/\beta_0`$ and $`F(s)\le\frac12\beta_0d`$, the hypothesis holds. If $`d<2/\beta_0`$, then $`|A|\le4e^{Cd}`$ with an absolute constant $`C`$ (by Chebyshev's inequality $`|\{X\ge d/2\}|\le4/|A|`$; use Sudakov's inequality and (0.3)), so $`K=|A|/d`$ lies in an interval $`[\beta_0/2,\,C(\beta_0)]`$, and $`F(s)\ge|A|\log I_0(s/K)\ge Kd\log(1+\frac{s^2}{4K^2})\ge c(\kappa,\beta_0)d`$ ([BE], end of Section 2). So a smaller constant excludes this case. The note says that "the first part holds" with signed measures; this is right also in this sense.

## 3. Details

**(a) Theorem A.**

*Where signed measures enter.* Only in Step 3, $`\mu_M=\nu_M-\nu_M*\sigma_M`$. Steps 1, 2, 4 and 5 are statements on the probability measures $`\nu_M`$ and $`\nu_M*\sigma_M`$. With probability measures the proof fails at this place and at no other. The measure is real; complex measures are not needed.

*The norm.* $`\|\mu_M\|\le\|\nu_M\|+\|\nu_M*\sigma_M\|=2`$, so $`\|\mu\|=\frac12\|\mu_M\|\le1`$ exactly.

*Corollary A1* is correct. $`p=p_M/\|p_M\|_\infty`$ is the polynomial of Theorem A, and $`\int h\,d\mu=\sum_\chi\hat h(\chi)\hat\mu(-\chi)`$; so $`\kappa/16<\|p-h\|_\infty+\delta\sum|\hat h|`$. This direction needs no Hahn–Banach theorem. The converse statement in parentheses is right, too: $`|||f|||=\inf_h(\|f-h\|_\infty+\delta\sum|\hat h|)`$ is a seminorm on $`C(G)`$ with $`|||f|||\le\|f\|_\infty`$; a measure $`\mu`$ satisfies $`|\int f\,d\mu|\le|||f|||`$ for all $`f`$ if and only if $`\|\mu\|\le1`$ (take $`h=0`$) and $`|\hat\mu|\le\delta`$ (take $`f=h=\chi`$); so the formula is the Hahn–Banach theorem.

*Can the conclusion be had trivially?* I found no way, and point 7 shows that every argument has to use the hypothesis on $`F`$. The simple constructions give the following.

1. $`\delta`$ times a unit mass: $`N^\pm_\delta(A)\ge\delta`$. So the theorem is trivial for $`\delta\ge\kappa/16`$. For smaller $`\delta`$ this measure does not help.
2. Half the difference of two unit masses is never admissible for $`\delta\le\frac12`$: for $`z\ne0`$ in $`G`$ the numbers $`\chi(z)`$ form a nontrivial subgroup of $`𝕋`$, so $`\frac12|\chi(z)-1|\ge\frac{\sqrt3}2`$ for some $`\chi`$.
3. $`\frac12(\nu-dx)`$ with $`\nu\in P_{2\delta}`$: $`N^\pm_\delta(A)\ge\frac12N_{2\delta}(A)`$. So a theorem for probability measures implies one for signed measures. I know no converse.
4. A measure $`\mu`$ which does not depend on $`p`$: with $`p_g=\sum g_aa`$, $`𝔼|\int p_g\,d\mu|\le(2\sum_{a\in A}|\hat\mu(-a)|^2)^{1/2}\le\delta(2|A|)^{1/2}`$, which is of the order $`\delta d^{-1/2}`$ relative to the bound $`(|A|d)^{1/2}`$ for the norm.
5. $`\bar p\,dx/\|p\|_1`$, if $`\max|\hat p|\le\delta\|p\|_1`$: this gives $`\|p\|_2^2/(\|p\|_1\|p\|_\infty)`$. For $`p=p_g`$ and the least $`d`$ in (0.3) this is about $`2(2/\pi)^{1/2}d^{-1/2}`$ for large $`d`$ (concentration of $`\|p_g\|_2`$, $`\|p_g\|_1`$, $`\|p_g\|_\infty`$ around $`(2|A|)^{1/2}`$, $`(\pi|A|/2)^{1/2}`$, $`(|A|d)^{1/2}`$).
6. If $`C_A`$ contains $`p`$ with $`\max|\hat p|\le\delta\|p\|_\infty`$, then $`\nu=(1+\mathrm{Re}(\omega p)/\|p\|_\infty)\,dx`$ is in $`P_\delta`$, and for suitable $`|\omega|=1`$ we get $`N_\delta(A)\ge\frac12(\|p\|_2/\|p\|_\infty)^2`$. For $`A=\{1,\dots,n\}`$, $`n\ge2\delta^{-2}`$, Rudin–Shapiro polynomials give $`N_\delta(A)\ge\frac14`$. So for sets with "flat" polynomials the first part is simple, also with probability measures.
7. The conclusion is false without a hypothesis: $`N^\pm_\delta(A)\le\delta S(A)`$ for a Sidon set with the constant $`S(A)`$.

*What is not obvious:* for every set with few relations there is a lower bound which does not depend on $`\delta`$ and has no factor $`d^{-1/2}`$. The reason is that all large coefficients of the random measure $`\nu_M`$ can be removed by subtracting a smoothed copy, and that the price in entropy is only $`C_3\log(2/\eta)\,q(E_M)`$, where $`q(E_M)`$ is small against $`\kappa^2d`$ in the mean.

**(b) Theorem B.**

*The measure and the active set.* $`D(\nu^M\|dx)<\infty`$, so $`\nu^M=g\,dx`$; $`\hat\nu^M\to0`$ at infinity, so $`\mathrm{Act}(M)`$ is finite, and outside of $`\mathrm{Act}(M)\cup\{0\}`$ the supremum of $`|\hat\nu^M|`$ is less than $`\delta`$. (F) is used once, in (4.1), for $`T=\mathrm{Act}(M)`$ and the given $`c`$.

*Connected / torsion-free.* It is needed for one step of Lemma 4: $`\nu`$ gives no mass to the zero set of a polynomial $`\ne0`$; this gives the weights (W3 shows that the step fails otherwise). It is used a second time in 4.1, for the equivalence of the norms on $`\mathrm{span}(T)`$; there it is convenient, but not necessary, because $`g>0`$ almost everywhere in every group (if $`|\{g=0\}|>0`$, then $`(1-\varepsilon)\nu^M+\varepsilon dx`$ gives a larger value for small $`\varepsilon`$). That $`\langle A\rangle\congℤ^r`$ is only a convenience.

*Coupling, marginals, measurability.* Both marginals of $`k\,\nu\otimes\nu`$ are exactly $`\nu`$, because $`K_S(x,x)=|S|`$ for every $`x`$ and $`K_S`$ is a reproducing kernel; $`k\le|S|`$; $`k`$ is continuous. $`k`$ depends on $`M`$, but not on $`a`$; this is needed, because one takes the mean over $`a`$ with one measure $`\nu_2`$. (4.1) is a pointwise inequality between $`\omega(M)`$ and a continuous function $`\Phi(M)`$, and Lemma 2.2 of [BE] uses only $`\Phi`$; so no measurability of $`\omega(M)`$, $`\mathrm{Act}(M)`$ or $`S`$ is needed.

*The choice $`c=z(t)`$.* It is allowed: Lemma 2.2 of [BE] is applied for each fixed $`t`$ with its own $`\Phi`$, and $`z(t)`$ is a number, not a random variable. $`z(t)\in(0,1)`$ for $`0\le t<1`$: $`0\le y(t)\le\frac12\kappa^2t<\frac12`$, $`0<\beta\le\frac12`$.

*Differential inequality and integration:* correct, with the stated constants; see Section 4.

**(c) Extreme cases.** *$`T`$ or $`E_M`$ empty:* in Theorem B $`S=S'=\{0\}`$, $`k=1`$, and Lemma 4 is trivial; in Theorem A $`\sigma_M=dx`$, $`\hat\mu_M(0)=0`$ and the entropy in Step 4 is $`0`$. *$`|A|=1`$:* $`K=1/d`$, $`X=d\,\mathrm{Re}\,a`$, $`F(s)\ge\log I_0(sd)`$ (with equality if $`a`$ has infinite order), $`N_\delta(\{a\})\le\delta`$ and $`N_\delta^\pm(\{a\})=\delta`$. The hypotheses are never satisfied (for Theorem A $`\beta_0\le\kappa^4/576`$ and $`d\ge1/\beta_0`$, but $`\log I_0(6\kappa^2d)>5\kappa^2d`$ there; for Theorem B $`\log I_0(3\kappa^2d)/d`$ is increasing in $`d`$, and at $`d=\pi/2`$ it is much larger than $`\beta_0`$). So there is no contradiction for $`\delta<\kappa/16`$. *$`d`$ close to* $`1`$ does not occur (W6). *$`F(3\kappa^2)`$ with $`\kappa=1`$:* $`F(s)\le sd`$ is finite for all $`s`$; every formula holds; the hypothesis is then never satisfied for large $`d`$ (W5).

**(d) The introduction.** Nothing in it is stronger than what is proved. "Nothing in this note answers the question of Pigno and Saeki" stands in bold type, and "Theorem A is not a statement on that question either" is right and important. The sentence "for the integers, and as far as I know for all groups of unbounded exponent, both parts are open" is consistent. A positive answer to the whole question for one such group would give one for $`ℤ`$ (`NOTE-GROUPS-WITH-TORSION-OF-BOUNDED-RANK.md`, Theorem A). The first part alone, in the form of Theorem B without (F), would also pass from one such group $`\Gamma`$ to $`ℤ`$, with $`\beta_0/2`$ in place of $`\beta_0`$: if $`\Gamma`$ does not contain $`ℤ`$, it contains $`ℤ/p`$ for arbitrarily large integers $`p`$, and for a fixed finite $`A\subsetℤ\setminus\{0\}`$ and $`p\to\infty`$ the image $`A_p\subsetℤ/p`$ satisfies (0.3) with the same $`d`$, $`F_{A_p}(s)\to F_A(s)`$, and $`\limsup N_\delta(A_p)\le N_\delta(A)`$ (multiply the coefficients of the measure by $`(1-|j|/p)_+`$; a polynomial of fixed degree with maximum $`1`$ on the $`p`$-th roots of unity has maximum $`1+O(1/p)`$ on $`𝕋`$). For the second part I know no formulation for groups of unbounded exponent; so there I can only confirm that the text claims nothing. The only thing that a reader could misunderstand is the status of (F); W1 removes this. (W7 is a matter of precision.)

**(e) Credits.** The attributions to [BE] (variational method, comparison of two and four copies, rank bound, differential inequality), to [W] (Lemma 1, Proposition 3 (a), (b), precision depending on $`t`$) and to [FF] agree with these texts. It is right that Fact 3 is [BE], Lemma 2.3, for $`\nu=\mu`$ with the same constant. For Theorems A and B, Lemma 4 and Question Q the text says that no search of the literature was made; it claims no novelty and says nothing on the work of Chang or Sanders. So there is nothing to correct except W10. The statements on who communicated what cannot be checked from the files.

## 4. The derivation, line by line

**Section 0.** (0.2): in a relation on $`Q\cup\{\chi\}`$ the coefficient of $`\chi`$ is not $`0`$; the case $`\chi=0`$ is included. $`F`$ is convex, $`F'(0)=\int X=0`$ because $`0\notin A`$. (0.4): $`\mathrm{Cov}(\mathrm{Re}(gz),\mathrm{Re}(gz'))=\mathrm{Re}(z\bar z')`$, and $`X(0)=|A|/K=d`$.

**Fact 1.** The representatives $`I_z`$ with minimal $`\sum2^i`$ shatter only sets without relations; $`\sum_{D_-}2^i<\sum_{D_+}2^i`$ since the largest index is in $`D_+`$. Sauer–Shelah gives $`\sum_{j\le q}\binom Jj\le(eJ/q)^q`$ for $`J\ge q\ge1`$. For $`q=0`$ all $`y_i=0`$, and there is one sum.

**Fact 2.** With $`c=\eta^2/2\le\frac12`$, $`u=J/q\ge1`$: $`\frac c2u\le\log(1+c)u\le1+\log u`$. The function $`\frac c2u-1-\log u`$ increases for $`u>2/c`$, and at $`U=\frac{16}cL`$, $`L=\log\frac2c\ge\log4`$, it is $`8L-(1+\log8+L+\log L)>0`$; so $`u<U`$. $`eU=\frac{64e}{\eta^2}\log\frac2\eta\le(2/\eta)^7`$ for $`\eta\le1`$; so $`C_3=7`$ is enough. At the end $`|S\cap(S+\chi)|=2|S|-|S\cup(S+\chi)|>(1-c)|S|`$ for $`\chi\in E`$, and $`\hat\sigma(\chi)=|S\cap(S+\chi)|/|S|\in[0,1]`$ for all $`\chi`$. The property $`0\le\hat\sigma\le1`$, which is used in Step 3 of Theorem A, is not in the statement of [W], Proposition 3; it is proved here.

**Fact 3.** The product $`\prod(1+\tanh t\,\mathrm{Re}\,b)`$ has integral $`1`$ because $`Q`$ is quasi-independent (this also holds for $`b`$ with $`2b=0`$). $`nt\delta^2\le D(\nu_1\|dx)+nt^2/2`$ with $`t=\delta^2`$. $`D(\nu_1\|dx)=\int\log h\,d\nu_1\le\log\int h^2`$.

**Theorem A.**

* *Step 1.* $`𝔼Z_M=e^{\kappa^2d/2}`$, $`𝔼Z_M^2=e^{\kappa^2d+F(\kappa^2)}`$. Lipschitz constant: $`|\log Z_M-\log Z_{M'}|\le\sum|M_a-M'_a|\le|A|^{1/2}|M-M'|`$, so $`\kappa K^{-1/2}|A|^{1/2}=\kappa d^{1/2}`$. $`e^{-2}<\frac14`$, so the two events intersect. $`F(\kappa^2)+2\le\beta d+1\le2\beta d`$ uses the summand 1 in the hypothesis; $`\log2\le\beta d\le\beta^{1/2}d`$ uses it, too. Total loss $`\le3\beta^{1/2}d`$.
* *Step 2.* The six differences are $`u,\ w,\ w-u,\ w-u,\ w-2u,\ -u`$; the variance of the sum is $`4\kappa^2d+2\kappa^2[2X(u)+2X(w-u)+X(w)+X(w-2u)]`$; half of it is in the exponent. Hölder: $`\frac13+\frac13+\frac16+\frac16=1`$, all four factors become $`\int e^{6\kappa^2X}`$; so $`e^{2\kappa^2d+F(6\kappa^2)}`$. $`\beta+12\beta^{1/2}\le13\beta^{1/2}`$.
* *Step 3.* $`2\cdot13=26`$. $`q(E_M)=0`$ if and only if $`E_M=\emptyset`$, because $`0\notin E_M`$. $`\hat\mu_M(0)=1-\hat\sigma_M(0)=0`$; on $`E_M`$ $`|\hat\mu_M|\le1-\hat\sigma_M\le\delta`$; elsewhere $`|\hat\mu_M|\le|\hat\nu_M|\le\delta`$. The sets $`\{M:E_M=E\}`$ are Borel sets, since only the countably many characters in $`\langle A\rangle`$ matter.
* *Step 4.* The density of $`\nu_M*\sigma_M`$ is at most $`e^{Lq(E_M)}`$. $`4\cdot26=104`$; $`4\cdot\frac{\kappa^2d}{32}=\frac{\kappa^2d}8`$.
* *Step 5.* $`\frac12-\frac18=\frac38`$, $`\frac38-\frac18=\frac14`$. $`𝔼\|p_M\|_\infty\le\kappa d`$. The mean of $`\int H_Md\mu_M-\frac\kappa8\|p_M\|_\infty`$ is at least $`\frac18\kappa^2d>0`$. $`\beta_0`$ depends only on $`\kappa,\delta`$ ($`L=C_3\log(2/\eta)`$, $`\eta=(2\delta)^{1/2}`$) and is at most $`\kappa^4/576<1`$.

**Lemma 4.**

* (i) The zero set of $`\sum c_ss`$ has Haar measure $`0`$, so $`\mu`$ does not charge hyperplanes, and compactness gives $`\eta`$. With $`\det R=1`$: $`\Phi(R)\ge(1-\frac1{2n})\alpha_1+\frac1{2n}\alpha_n-C_\eta`$, and $`\alpha_n\ge-(n-1)\alpha_1`$ gives $`\frac12\alpha_1-C_\eta`$. The derivative at a minimum is $`\int\langle Rv,v\rangle^{-1}v\otimes\bar v\,d\mu-\frac1nR^{-1}=0`$. $`w`$ is bounded from both sides because $`|s(x)|^2=n`$. The kernel is $`\langle B^{-1}\varphi(x),\varphi(x')\rangle`$, $`\varphi=ws`$, so $`K_S(x,x)=w^2\langle B^{-1}s,s\rangle=n`$ for every $`x`$. The functions $`ws`$, $`s\in S`$, are linearly independent in $`L^2(\nu)`$ ($`B`$ is positive definite), so $`\dim W'=|S'|`$.
* (ii) $`\int|K_S(x,x')|^2d\nu(x')=K_S(x,x)=|S|`$.
* (iii) $`|R|\le\|h\|(\int(1-K'(x,x)/|S|)^2d\nu)^{1/2}\le c^{1/2}\|h\|`$ since $`|a|\le1`$. $`hW'\subset W`$ is the only place where $`S'+T\subset S`$ is used. $`P'\subset P`$ gives $`PaP'=(PaP)P'`$. $`\|PaP\|^2_{HS}=\iint|K_S|^2\overline{a(x)}a(x')\ge0`$. So $`\|h\|\le c^{1/2}+J^{1/2}`$ with $`J=\iint k\,\bar aa'\,d\nu d\nu`$, and $`\|h\|^2\le2c+2J`$.

**Theorem B, 4.1.** Passing to $`\langle A\rangle`$: the map $`G\to\widehat{\langle A\rangle}`$ is onto and preserves the Haar measure, so $`F`$ and (0.3) do not change; images of measures and invariant liftings show that $`N_\delta(A)`$ does not change. For the three lemmas of [BE] on $`𝕋^r`$ I carried out the changes.

* *Lemma 2.1.* $`f=H_\xi-\Pi_MH_\xi`$ is real, linear in $`\xi`$, $`|f|\le C_M|\xi|_1`$, and orthogonal to $`\mathrm{span}(T)\ni1`$. $`(1+f)\nu^M\in P_\delta`$ if $`C_M|\xi|_1\le\frac12`$ and $`\delta_1+C_M|\xi|_1\le\delta`$, where $`\delta_1<\delta`$ is the supremum over the inactive characters. As $`\log g\in L^1(\nu^M)`$, the linear term $`\ell(\xi)=\int f(H_M-\log g)d\nu^M`$ is defined, and it is $`0`$ by maximality. Result: $`V(M+\xi)\ge V(M)+\int H_\xi d\nu^M+\frac12\|f\|^2-C'_M|\xi|_1^3`$.
* *Lemma 2.2.* $`𝔼\|H_\xi-\Pi_MH_\xi\|^2=\kappa^2hd(1-\omega(M))`$ uses that $`\Pi_M`$ commutes with conjugation. $`q_h\ge0`$, Fatou's lemma, $`𝔼\Phi<\infty`$: as in [BE]. $`C'_M`$ and $`r_M`$ enter only for fixed $`M`$ and $`h\to0`$.
* *Lemma 2.3* holds for $`\mu=\nu_M`$, whose density is bounded; its proof does not use that $`G`$ is finite.
* $`\sum|\hat\nu_M|^4\le\sum|\hat\nu_M|^2=\int(d\nu_M/dx)^2\le e^{4|M|_1}`$.

**4.2.** $`\frac2{|A|}\sum_a\mathrm{Re}\,a(x-x')=\frac{2K}{|A|}X(x-x')=\frac2dX(x-x')`$. $`D(\nu_2\|\nu_M\otimes\nu_M)=\int\log k\,d\nu_2+2D_M`$, because both marginals are $`\nu^M`$. (0.1) with $`2\kappa^2X`$, divided by $`\kappa^2d`$, gives (4.1).

**4.3.** $`𝔼D_{M(t)}\le y(t)d`$. $`𝔼\log\sum|\hat\nu_M|^4\le(2\beta+4y)d`$ and $`𝔼\log\iint e^{2\kappa^2X}d\nu_Md\nu_M\le(\beta+2y)d`$ agree with [BE], 2.5, where only $`F(3\kappa^2)`$ enters. So $`𝔼q(\mathrm{Act})\le4\delta^{-4}(4y+\beta)d`$, and

```math
D^+y\le\tfrac{\kappa^2}2\,𝔼\Phi\le\kappa^2c+\tfrac12\bigl(4\delta^{-4}C_F\log\tfrac2c\,(4y+\beta)+2y+\beta+2y\bigr),
```

which is the displayed inequality. With $`c=z`$ and $`4y+\beta\le4z`$: $`D^+z\le z(\kappa^2+2+8\delta^{-4}C_F\log\frac2z)\le C_5z\log\frac4z`$, $`C_5=3+8\delta^{-4}C_F`$, since $`\log\frac4z>1`$. The lower right derivative of $`e^{C_5t}\log(4/z)`$ is $`\ge0`$, so the function is nondecreasing, and $`z(0)=\beta`$ gives $`z(1)\le4(\beta/4)^{\exp(-C_5)}`$. This is at most $`\frac14\kappa^2`$ exactly for $`\beta\le4(\kappa^2/16)^{\exp(C_5)}`$, which is less than $`\frac12`$. End: $`\frac14\kappa^2d\le𝔼V(M(1))\le N_\delta(A)\,𝔼\|p_{M(1)}\|_\infty\le N_\delta(A)\,\kappa d`$.

**Remark after the proof.** For $`L(c)`$ in place of $`C_F\log(2/c)`$ the inequality is $`D^+z\le Cz(1+L(z))`$, and Osgood's condition is the stated one. For $`L=c^{-s}`$ the comparison solution $`z'=Cz^{1-s}`$ leaves $`0`$. For constant $`c`$ Gronwall's inequality gives $`y(1)\le(\kappa^2c+\frac\Lambda4\beta)\frac{e^\Lambda-1}\Lambda`$ with $`\Lambda=2+8\delta^{-4}C_F\log\frac2c`$, which is of the stated order; it is larger than $`\kappa^2`$ since $`8\delta^{-4}C_F\ge8`$.

**Section 1, text around Question Q.** The lower bound $`2^q`$, the upper bounds $`(2q+1)^q`$, $`2^{(2C_1+2)q}`$, $`N^q`$ and $`6^q`$, the equivalence with "$`C^q`$ sets $`R`$ are enough", and the two necessary conditions after Proposition C ($`(1-c)^{-1}\le4^c`$ and $`cu\le\frac32`$) are correct. The quotation of [FF], proof of Lemma 3.1, in Section 6, Remark 1, is correct.

## 5. Second derivation of the critical step

The critical step is Lemma 4: exact marginals, and no condition on the coefficients of $`\Pi_Ta`$. With the notation of its proof let $`\theta(x)=1-K'(x,x)/|S|\in[0,1]`$, $`\int\theta\,d\nu\le c`$. In the Hilbert space $`HS\oplus L^2(\theta\nu)`$ consider
```math
U=\bigl(|S|^{-1/2}PaP',\,a\bigr),\qquad V=\bigl(|S|^{-1/2}hP',\,h\bigr).
```
Since $`hP'=PhP'`$,
```math
\langle U,V\rangle=\frac1{|S|}\int a\bar h\,K'(x,x)\,d\nu+\int a\bar h\,\theta\,d\nu=\int a\bar h\,d\nu=\|h\|^2,
```
```math
\|V\|^2=\int|h|^2\Bigl(\frac{K'(x,x)}{|S|}+\theta\Bigr)d\nu=\|h\|^2,\qquad\|U\|^2\le\frac1{|S|}\|PaP\|^2_{HS}+\int\theta\,d\nu\le J+c .
```
So $`\|h\|^4\le\|h\|^2(J+c)`$, that is, $`\|\Pi_Ta\|^2\le c+J`$. This implies the lemma.

*Independent check for $`\nu=dx`$.* Then $`w=1`$, $`k(x,x')=|S|^{-1}|\sum_{s\in S}s(x-x')|^2`$, and with $`m(\chi)=|S\cap(S+\chi)|/|S|`$ the inequality reads $`\sum_{\chi\in T}|\hat a(\chi)|^2\le c+\sum_\chi m(\chi)|\hat a(\chi)|^2`$. It is evident, because $`S'+\chi\subset S\cap(S+\chi)`$ gives $`m(\chi)\ge1-c`$ for $`\chi\in T`$, and $`\sum|\hat a|^2\le1`$.

## 6. Numerical tests (no proof; the programs are in `checks/sumsets-1/`)

* `test_facts.py`. Fact 1: 4000 random sequences in $`ℤ`$, $`ℤ/m`$, $`ℤ^3`$ in exact arithmetic; no violation, equality occurs. Fact 2: 60 sets, exact. Fact 3: 400 measures on $`ℤ/N`$. The identity $`\sum|\hat\nu_M|^4=Z_M^{-4}I_M`$, the Hölder step of Step 2 and the Young step of [BE], 2.5: 300 cases, also with 2-torsion. No violation.
* `test_stepA.py`. Steps 3 and 4 of Theorem A on $`ℤ/N`$, 1500 cases: $`|\hat\mu_M|\le\delta`$, $`\hat\mu_M(0)=0`$, $`\|\mu_M\|\le2`$, the energy inequality. No violation.
* `test_lemma4.py`. Lemma 4 on $`𝕋`$ (400 points) and $`𝕋^2`$ ($`24\times24`$ points), 65 configurations with an ascent over $`a`$: both marginals equal $`\nu`$ up to $`10^{-6}`$; the largest value of $`\|\Pi_Ta\|^2/(2c+2J)`$ is $`0.5`$, in accordance with W2.
* `test_41.py`. (4.1) for the maximiser $`\nu^M`$ and its own active characters on $`𝕋`$ (192 points), 5438 cases $`(M,S',S)`$: the left side is at most $`0.46`$ times the right side, and at most $`0.92`$ times the right side of the form with constant 1.
* `test_variational.py`. Lemma 2.1 of [BE] with $`\Pi_M`$, the inequality of Lemma 2.2 and the three expectations of 4.3, in three examples with 400 paths each; duality gap below $`10^{-10}`$. All consistent. (One entry, $`𝔼D_M`$ at $`t=0.1`$ in the third example, is above its bound by $`0.004`$, which is one standard error with 400 paths; what is tested there is $`𝔼\log Z_M\le\frac12\kappa^2td`$, and with 200000 samples the two numbers are $`0.2346`$ and $`0.2384`$.)
* `test_flat.py`. $`A=\{1,\dots,n\}`$, $`n=16,\dots,1024`$: the value $`\frac14`$ of point 6 in Section 3 (a), and $`F(s)/d`$ against the lower bound in W5.

## 7. What I did not check

* The proofs of Propositions D and E, of [W] and of [CQ]. I read Proposition C with its proof because W1 needs it. In the statements of the other parts I saw nothing that contradicts my part.
* The results of [BE], [FF] and the other public notes were taken as given, except [BE], Section 2, which was checked as far as Theorem B needs it on $`𝕋^r`$.
* The literature: only the two arXiv papers named in W10. Whether Question Q or the property (F) is treated in the literature was not searched.
* The Rudin–Shapiro polynomials, Slepian's and Sudakov's inequalities and the bound for $`I_0`$ are used in my remarks as standard facts, from memory.
