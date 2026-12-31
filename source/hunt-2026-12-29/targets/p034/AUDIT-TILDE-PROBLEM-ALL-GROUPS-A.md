*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-TILDE-PROBLEM-ALL-GROUPS.md` (the note) and of `NOTE-TILDE-PROBLEM-LIMIT-OF-METHOD.md` (the supplement): Sections 1, 2 and 3 of the note. Its verdict on this part is VALID: no gap, no wrong constant and no unstated hypothesis. The findings in Section 6 are optional: 1 and 2 are carried out in the published version; for 3 nothing is renamed, but Section 3.1 now has a sentence on the letters with several meanings; 4 is a pointer after Proposition 5. Section 7 contains second proofs of Lemma 1, Lemma 4 and Proposition 5. sha256 of the original report: c8c7b9cb20dc072245b5fd7291c1b9ed3ba609c62cb5fdaee11d7beb47ac79ff.*

# Audit A of `NOTE-TILDE-PROBLEM-ALL-GROUPS.md`: Sections 1, 2 and 3

Object: the audited version, 72334 bytes, sha256 34b2d7b72077e7e326ee5829f990dfc2e5ef1905df2dff6d57c0a61ab25c9a39 (checked). The hash of the supplement also agrees. I did not look at reports of other agents.

## 1. Verdict

**Sections 1 to 3 as a whole: VALID.** I found no gap, no wrong constant and no unstated hypothesis. No correction is needed. Section 6 has four optional remarks on wording and presentation.

| Item | Verdict |
|---|---|
| Section 1: kernels, (T) implies (S), definitions (i) and (ii) of $`\tilde A(\Lambda)`$, "Sidon iff $`A(\Lambda)=c_0(\Lambda)`$" | VALID |
| Section 1: "only if" in Pisier's theorem | VALID |
| Lemma 1 for (S) | VALID |
| Lemma 1 for (T) | VALID |
| Lemma 2 (splitting) | VALID |
| Lemma 3 (count of shattered pairs) | VALID |
| Lemma 4 (shattered families contain large quasi-independent families) | VALID |
| Proposition 5 (entropy) | VALID |
| Corollary 6 | VALID |

Theorem 1, Theorem 2 and Corollary 3 are stated in Section 1 but proved in Sections 6 and 7, which belong to report C. The statements are well posed. I read Sections 4 to 11 once, recomputed the main constants and found no error (Section 8 below); this is not a second audit of them.

**Where would an error be, if the claim were wrong?** In my part there are two candidates.

1. Lemma 1 for (T). It is the only place where the hypothesis enters, and only the coefficients on $`R=-\Lambda\cup\{0\}`$ are controlled.
2. Proposition 5. The simple argument with a maximal quasi-independent set gives only $`\log|X|\le C(\eta)\,q\log(2+q)`$ with $`q=q(T)`$. The whole proof needs the bound without the factor $`\log(2+q)`$.

I proved both a second time by different methods (Section 7).

## 2. Section 1, line by line

* **Kernels.** $`k=|H|^{-1}|\sum_{\chi\in H}\chi|^2`$ has $`\hat k(\gamma)=|H\cap(H+\gamma)|/|H|\in[0,1]`$. The set $`H`$ exists because $`E`$ generates a finitely generated abelian group. Correct for every $`\Gamma`$.
* **Definition (i).** $`\sum a_\gamma\hat\mu(\gamma)=\int\sum a_\gamma\overline\gamma\,d\mu`$, and $`\sum a_\gamma\overline\gamma(x)=\sum a_\gamma\gamma(-x)`$ has the same supremum norm as $`\sum a_\gamma\gamma`$. Conversely Hahn–Banach and Riesz give $`\nu`$ with $`\int\gamma\,d\nu=\varphi(\gamma)`$, and the reflected measure has $`\hat\mu(\gamma)=\int\gamma\,d\nu`$. Neither countability nor metrizability is used.
* **Definition (ii).** $`\{\varphi\ne0\}=\bigcup_n\{|\varphi|\ge1/n\}`$ is countable also for uncountable $`\Gamma`$, so a sequence of kernels is enough. The convergence is uniform because $`|\varphi_n|\le|\varphi|`$. In the converse a cluster point is used, not a convergent subsequence; this is correct for non-metrizable $`G`$. For $`\gamma\in\Lambda`$ the number $`\hat\mu(\gamma)`$ is a cluster point of the convergent sequence $`\varphi_n(\gamma)`$, and a uniform limit of functions in $`c_0(\Lambda)`$ is in $`c_0(\Lambda)`$.
* **Sidon iff $`A(\Lambda)=c_0(\Lambda)`$.** $`c_0(\Lambda)^*=\ell^1(\Lambda)`$ for every index set. An operator between Banach spaces is onto iff its adjoint is bounded below, and finite sums are dense in $`\ell^1(\Lambda)`$. Correct.
* **"Only if" in Pisier's theorem.** The functional $`\sum a_\gamma\gamma\mapsto\sum a_\gamma\varepsilon_\gamma`$ on $`C_A`$ has norm at most $`C'`$. So there is a (complex) measure with $`\|\mu_\varepsilon\|\le C'`$ and $`\int\gamma\,d\mu_\varepsilon=\varepsilon_\gamma`$. Parts (b), (c), (d) of the proof of Lemma 4 use only this and, in the case $`\tau v<8`$, one character different from 0, which exists since $`0\notin A`$. $`w'=1/C'\le1`$ because $`C'\ge1`$. Correct, with the constant stated.

## 3. Lemma 1, line by line

* **Negation.** The failure for $`c`$ gives a counterexample for every $`(\delta,\Phi,\Psi)`$, and then $`c<1`$. Smoothing changes $`\int p\,d\nu=\sum\hat p(\gamma)\hat\nu(-\gamma)`$ only through $`\hat k`$ on $`-F`$, and $`|\hat k|\le1`$ keeps the smallness on $`(R+\Psi)\setminus\{0\}`$.
* **Order of choice.** $`\delta_{J+1},\Phi_{J+1},\Psi_{J+1}`$ depend only on $`G_J`$ and $`p_1,\dots,p_J`$; nothing is used before it is chosen. $`\delta_{J+1}\le c\,2^{-4}\cdot\frac87<1`$.
* **Translate.** $`\int_G\int G_Jp_tg_t\,dx\,dt=\int G_J\int pg>c\int G_J`$, and $`\int pg`$ is real, so $`t`$ exists. $`p_t`$ has the same spectrum as $`p`$, and $`|\hat g_t|=|\hat g|`$.
* **(2.1).** The term $`\psi=\chi`$ is $`\hat G_J(\chi)\hat g_t(0)=\hat G_J(\chi)`$. For $`\chi\in R`$, $`\psi\in\mathrm{spec}\,G_J`$, $`\psi\ne\chi`$ we have $`\chi-\psi\in(R+\Psi_{J+1})\setminus\{0\}`$. So (2.1) holds on $`R`$, and it is claimed only there.
* **Masses.** $`0\in R`$ gives $`|\int G_{J+1}-1|\le c/8<\frac18`$.
* **Limit.** $`\hat G_J`$ is a Cauchy sequence in $`\ell^\infty(R)`$ with finite supports, so the limit is in $`c_0(R)`$. On $`R`$ every weak* cluster point has the transform $`\lim\hat G_J`$. In case (T) nothing is claimed about $`\hat\mu`$ off $`R`$, and nothing is needed there.
* **Lower bound.** For $`J\ge j`$ the number $`m_J`$ contains $`1+\|\hat p_j\|_{\ell^1}`$, and $`-F_j\subset-\Lambda\subset R`$ in both cases. The errors add up to at most $`\sum_{J\ge1}c2^{-J-4}=c/16`$ (the text uses the weaker $`c/8`$). So $`|\int p_j\,d\mu|>c/4`$.
* **Signs and contradiction.** $`\hat{\tilde\mu}(\gamma)=\hat\mu(-\gamma)=\int\gamma\,d\mu`$. Under (S) it is in $`c_0(\Gamma)`$. Under (T) its restriction to $`\Lambda`$ is in $`c_0(\Lambda)`$, because $`-\Lambda\subset R`$. For the function $`f`$ obtained, $`\int p_j\,d\mu=\int f(x)p_j(-x)\,dx`$. The finite set $`\mathrm{spec}\,h`$ meets only finitely many of the disjoint sets $`F_j`$, so $`|\int p_j\,d\mu|<c/8`$ for large $`j`$. Contradiction. Correct for (S) and for (T).

## 4. Section 3, line by line

* **Lemma 2.** With $`a=t_j+w`$, $`\beta=\beta_j\in(0,\frac12]`$ we have $`ℙ(Y\le t_j)=1-\beta_j`$, hence $`\beta_{j+1}\le\beta_j/2`$. Abel summation gives $`4w^2\sum(2j+1)\beta_j\le4w^2\cdot3=12w^2`$. The mirror image uses $`-Y`$, $`-a`$ and the median $`-M`$. $`\sigma^2\le24w^2`$ contradicts the hypothesis.
* **Lemma 3.** $`24w^2=\frac3{32}\eta^2<\frac18\eta^2`$, so Lemma 2 applies. $`\beta>0`$ makes both sets nonempty; hence both are proper subsets and the induction runs. $`w`$ stays fixed and the separation is inherited. $`\sqrt{1-\beta}+\sqrt{\beta/2}\ge1`$ on $`[0,\frac12]`$ by concavity. If $`(I,h)`$ is shattered by both parts, then $`i\notin I`$. The new pair $`(I\cup\{i\},h')`$ is shattered by $`ℱ`$, by neither part, and it determines $`(I,h)`$. So $`s(ℱ)\ge s(ℱ_-)+s(ℱ_+)`$.
* **Lemma 4 (a).** The difference of the values at the two points for $`\varepsilon`$ and $`-\varepsilon`$ is at least $`2w'\sum|a_i|`$; the levels $`h_i`$ cancel. The symmetrisation gives $`\int\chi_i\,d\mu_\varepsilon=\vartheta\varepsilon_i`$ with $`\vartheta=1`$ or $`\mathrm i`$, and the norm stays at most $`1/w'`$.
* **Lemma 4 (b).** $`\varepsilon_i^2=1`$ gives the identity, for complex $`a_i`$ as well. The left side does not depend on $`\varepsilon`$, so the mean value is allowed. Khinchine's inequality for complex coefficients follows from the real one.
* **Lemma 4 (c).** All terms of $`Q^\ell`$ have the coefficient 1. A relation of length $`\ell`$ gives exactly $`\ell!`$ terms, and different relations give different terms. $`\ell!\ge(\ell/e)^\ell`$ gives $`B_1=2eB_0/w'`$.
* **Lemma 4 (d).** $`\tau B_1\sqrt{v/\ell}\le\frac14`$ iff $`\ell\ge16\tau^2B_1^2v=\tau v/4`$. The two events have probabilities at least $`\frac23`$ and $`\frac12`$, so they occur together. Two relations with disjoint supports add up to a relation with coefficients in $`\{-1,0,1\}`$, so removing a relation of maximal length leaves a quasi-independent family. $`\tau/8=w'^2/(2048e^2B_0^2)`$.
* **Proposition 5, first step.** $`x\mapsto f_x`$ is injective on $`X`$. $`\frac2w+1=\frac{32}\eta+1\le\frac{33}\eta`$. $`1\le v\le2k`$, so the binomial estimate holds. A restriction of a shattered pair is shattered, so Lemma 4 applies to the part of $`I`$ that belongs to real parts, or to imaginary parts. $`2\cdot32^2=2048`$.
* **Proposition 5, second step.** Hoeffding: $`2k(\eta^2/2)^2/16=k\eta^4/32\ge2\log N`$. $`k\le64\eta^{-4}\log N+1\le66\eta^{-4}\log N`$ because $`2\log2>1`$. Then $`z\le2\log(C_3\eta^{-5}z)`$ with $`C_3=66^2\sqrt2\,e`$. As $`z-2\log z\to\infty`$, $`z`$ is bounded by a number that depends only on $`\eta`$. $`T'`$ may contain repetitions; this is allowed in 3.1 and in Lemma 4. If $`q(T)=0`$, then $`\rho_T=0`$ and $`|X|\le1`$, in agreement with the statement.
* **Corollary 6.** A maximal separated set exists because the sizes are bounded. $`G=\bigcup(x+U)`$ by maximality and translation invariance.

## 5. Constants, special characters, tests

* **Constants.** See Sections 2 to 4 above: all correct. $`H(\eta)=2C_2C_4(\eta)\eta^{-2}`$ depends only on $`\eta`$: $`c_1,B_0,C_2,C_3`$ are absolute, and $`k`$ has been eliminated.
* **Special characters.**
  * *Order 2:* $`\mathrm{Im}\,\chi=0`$ cannot be shattered. For $`u=1`$ the coefficients 1 and $`-1`$ are counted separately, both in the definition of a relation and in the expansion of $`Q^\ell`$.
  * *Character 0, repetitions, $`\chi`$ and $`-\chi`$:* they are allowed in $`T`$, but they cannot occur in a shattered family, since the function is constant or the sign conditions contradict each other. The proof does not need this.
  * *Other finite order:* only the coefficients $`-1,0,1`$ occur in the argument, so nothing changes.
* **Computer tests.** They are evidence, not proof.
  * *Proposition 5.* I computed $`\log N(\eta)/q`$, where $`N(\eta)`$ is the size of a greedy $`\eta`$-separated set (for the lacunary sets and the cubes: among random points) and $`q`$ is exact or replaced by a lower bound.
    * Interval $`\{1,\dots,L\}`$, $`L=4,\dots,1024`$: the ratio decreases from 0.90 to 0.74 for $`\eta=1`$, and from 1.39 to 0.86 for $`\eta=\frac14`$.
    * All characters of $`𝔽_2^n`$: $`\log2`$. All characters of $`𝔽_3^n`$: $`\log3`$.
    * Lacunary set $`\{3^j:j<k\}`$, $`k\le5`$: the ratio decreases with $`k`$, for $`\eta=1`$ from 1.39 to 0.77.
    * Cubes $`\{-1,0,1\}^d`$, $`d=1,\dots,4`$: it decreases from 1.61 to 0.71 for $`\eta=1`$. This is the natural test for a lost logarithm: there $`\log N\sim\frac12d\log d`$, and $`q`$ is also of the order $`d\log d`$ (coin weighing problem).
    * Random subsets of $`ℤ_p`$: the ratio is below 1.
  * *Lemma 1:* identities and signs on $`ℤ_{211}`$, 300 random cases for (S) and (T), no violation.
  * *Lemma 2:* exact rationals, 200000 random distributions, geometric distributions and a search for bad cases. The largest $`\sigma^2/w^2`$ without a splitting is about 17 (allowed: 24).
  * *Lemma 3:* superadditivity of the number of shattered pairs in 32139 cases, exact integers, no violation.
  * *Lemma 4:* 260 families in groups such as $`ℤ_{60}`$, $`𝔽_2^5`$, $`𝔽_3^3`$, $`ℤ_2\timesℤ_3\timesℤ_8`$. I tested the $`\ell^1`$-inequality of (a), the count in (c) and the generating function used in 7.2 below; no violation.
* **General points.**
  * No constant is used before it is chosen, and none depends on something it must not depend on.
  * No genericity or smallness is assumed silently.
  * The quoted theorems (Hahn–Banach, Riesz, Khinchine, Chebyshev, Hoeffding) are used under their hypotheses.
  * No sentence of Sections 1 to 3 says more than is proved. The one sentence I could not check is the remark on Lemma 6 of [B1] (see "Sources" below).

## 6. Findings (all optional, none affects correctness)

1. *Section 3.4 (b), cosmetic.* Say how Khinchine's inequality is used for complex coefficients. Suggested text: "using Khinchine's inequality at every point *x* (for complex coefficients apply it to the real and to the imaginary parts)".
2. *Corollary 6, cosmetic.* The quantifiers are not repeated. Suggested beginning: "Let $`\eta\in(0,1]`$ and let *T* be a finite nonempty family of characters of *G*."
3. *Notation, cosmetic.* $`B_0`$ is the space $`B_0(\Lambda)`$ in Section 1 and Khinchine's constant in Lemma 4; *T* is the property (T), a family in Section 3 and an operator in Section 5. Renaming the constant (for example $`K_0`$) would help.
4. *Section 3.5, optional.* The proof in 7.3 below is shorter than Lemmas 2 and 3 together with 3.5, and it uses only the lemma of Sauer and Shelah. It could be added as a remark.

**Sources that I checked.**

* [MV], arXiv:math/0203275v3, 25 September 2002: Theorem 1, Lemma 5, Propositions 8 and 10 and Lemma 13 have the content and the numbers given in the note, and Theorem 1 there together with Lemma 4 does give Proposition 5.
* [B2], Ann. Inst. Fourier 35 (1985), no. 1, 137–148: the theorem of Section 2, its attributions and the method of Lemma 1 there are as described.
* [N]: Lemma 1 there is Lemma 1 for (S).
* The preprint [B1] was not accessible to me, so I could not check the sentence on its Lemma 6 in Section 2. Nothing depends on it. The other literature is the part of report D.

## 7. Second derivations

### 7.1 Lemma 1 by Baire's theorem (no product construction)

Let $`R=\Gamma`$ for (S), $`R=-\Lambda\cup\{0\}`$ for (T), and $`c>0`$. For a measure $`\mu`$ and a finite $`\Phi\subset\Lambda`$ let $`N_\Phi(\mu)=\sup\{|\int p\,d\mu|:p\in C_{\Lambda\setminus\Phi},\|p\|_\infty\le1\}`$.

*Step 1.* If $`\hat\mu|_R\in c_0(R)`$, then $`\inf_\Phi N_\Phi(\mu)=0`$. By (S) or (T), applied to the reflected measure, there is $`f\in L^1(G)`$ with $`\int p\,d\mu=\int f(x)p(-x)\,dx`$ for $`p\in C_\Lambda`$. If $`h`$ is a trigonometric polynomial with $`\|f-h\|_1\le\epsilon`$ and $`\Phi=\Lambda\cap\mathrm{spec}\,h`$, then $`N_\Phi(\mu)\le\epsilon`$.

*Step 2 ($`\Lambda`$ countable).* Let $`𝒦`$ be the set of all $`\hat\mu|_R\in c_0(R)`$ with $`\mu\ge0`$, $`\frac12\le\mu(G)\le1`$. It is nonempty and closed in the Banach space $`c_0(R)`$ (take weak* cluster points). As $`-\Lambda\subset R`$, $`\int p\,d\mu=\sum\hat p(\gamma)\hat\mu(-\gamma)`$ is a continuous function of $`\hat\mu|_R`$ for each $`p\in C_\Lambda`$. So $`N_\Phi`$ is a lower semicontinuous function on $`𝒦`$. Let $`\Phi_n\uparrow\Lambda`$ be finite. By Step 1 the closed sets $`\{N_{\Phi_n}\le c/4\}`$ cover $`𝒦`$. By Baire's theorem one of them contains a ball of $`𝒦`$ with some centre $`\hat\mu_0|_R`$.

*Step 3.* Mixing $`\mu_0`$ with a little of $`\frac34dx`$ and convolving with a kernel of Section 1 moves $`\hat\mu_0|_R`$ by an arbitrarily small amount in $`\ell^\infty(R)`$. So there are a trigonometric polynomial $`G_0\ge0`$ with $`\frac12<\int G_0<1`$ and $`r>0`$ such that $`N_{\Phi_n}\le c/4`$ on the ball of $`𝒦`$ with centre $`\hat G_0|_R`$ and radius $`r`$.

*Step 4.* Put $`\Phi=\Phi_n`$, $`\Psi=-\mathrm{spec}\,G_0`$, and let $`\delta\in(0,1)`$ with $`\delta\|\hat G_0\|_{\ell^1}<\min(r,\int G_0-\frac12,1-\int G_0)`$. Let $`\nu`$ and $`p`$ be as in Lemma 1 with $`\|p\|_\infty\le1`$; after smoothing, $`\nu=g\,dx`$ with a trigonometric polynomial $`g`$. For all $`t\in G`$ and $`\chi\in R`$ we have $`|(G_0g_t)^\wedge(\chi)-\hat G_0(\chi)|\le\delta\|\hat G_0\|_{\ell^1}`$, as in (2.1). So $`G_0g_t\,dx`$ belongs to that ball, and $`|\int G_0p_tg_t\,dx|\le c/4`$. The mean over $`t`$ gives $`|\int pg\,dx|\int G_0\le c/4`$, hence $`|\int p\,d\nu|\le c/2`$.

*Step 5 ($`\Lambda`$ uncountable).* Suppose that the assertion fails for $`c`$. Adding successively the spectra of counterexamples for all rational $`\delta`$ and all finite $`\Phi,\Psi`$ in the group obtained so far, we get a countable subgroup $`\Gamma_0`$ such that it fails for $`\Lambda_0=\Lambda\cap\Gamma_0`$ in $`\Gamma_0`$. But $`\Lambda_0`$ inherits (S) or (T) in $`\Gamma_0`$: a measure on $`G/\Gamma_0^\perp`$ lifts to a measure on $`G`$ whose transform is 0 off $`\Gamma_0`$, and one averages $`f`$ over the cosets of $`\Gamma_0^\perp`$. This contradicts Steps 2 to 4. □

### 7.2 Lemma 4 by exponential integrals (replaces (b), (c), (d))

Keep part (a): $`\|\mu_\varepsilon\|\le K:=1/w'`$ and $`\int\chi_i\,d\mu_\varepsilon=\vartheta\varepsilon_i`$. Let $`v=|J|`$ and $`Q=\sum_i(\chi_i+\overline{\chi_i})`$.

*Step 1.* $`\int e^{sQ}dx\le2e^{8K^2s^2v}`$ for $`0\le s\le\frac12`$. Let $`f=s\sum\chi_i`$ and $`f_\varepsilon=s\sum\varepsilon_i\chi_i`$. Since $`\vartheta f(x)=\int f_\varepsilon(x+y)\,d\mu_\varepsilon(y)`$, Jensen's inequality for $`|\mu_\varepsilon|/\|\mu_\varepsilon\|`$ gives $`\int e^{2|f|}dx\le\int e^{2K|f_\varepsilon|}dx`$ for every $`\varepsilon`$. Take the mean over $`\varepsilon`$. For real $`b_i`$ we have $`𝔼\,e^{4K|\sum\varepsilon_ib_i|}\le2e^{8K^2\sum b_i^2}`$, and $`e^{2K|z|}\le\frac12(e^{4K|\mathrm{Re}z|}+e^{4K|\mathrm{Im}z|})`$. So the right side is at most $`2e^{8K^2s^2v}`$. Finally $`sQ=2\,\mathrm{Re}f\le2|f|`$.

*Step 2.* As $`0\le1+s(\chi_i+\overline{\chi_i})\le e^{s(\chi_i+\overline{\chi_i})}`$ for $`0\le s\le\frac12`$, we get, summing over all relations including $`n=0`$,
```math
\sum_ns^{|n|}=\int\prod_i\bigl(1+s(\chi_i+\overline{\chi_i})\bigr)dx\le2e^{8K^2s^2v}.
```

*Step 3.* Let $`\tau=1/(64e^2K^2)`$. If $`\tau v<32`$, one member different from 0 suffices. Otherwise choose $`J_1`$ at random with density $`\tau`$. The expected number of relations with support in $`J_1`$ and $`|n|\ge\tau v/4`$ is at most
```math
e^{-\tau v/4}\sum_n(e\tau)^{|n|}\le2e^{-\tau v/4+\tau v/8}\le2e^{-4}<\tfrac1{20},
```
and $`ℙ(|J_1|<\tau v/2)\le\frac18`$. Removing a relation of maximal length as in the note leaves more than $`\tau v/4`$ members. So $`c_1=1/(2048e^2)`$ is admissible. □

### 7.3 Proposition 5 by random thresholds (replaces Lemmas 2 and 3 and Section 3.5)

Let $`X`$ be finite, $`\rho_T(x,y)\ge\eta`$ for $`x\ne y`$ in $`X`$, $`N=|X|`$. If $`2\le N<16`$, then $`q(T)\ge1`$ and $`\log N<3q(T)`$. Let $`N\ge16`$. Let $`\Omega`$ be the family of the $`2|I|`$ functions $`\mathrm{Re}\,\chi_i,\mathrm{Im}\,\chi_i`$, and let $`f_x(\alpha)`$ be the value of $`\alpha\in\Omega`$ at $`x`$. For $`x\ne y`$ in $`X`$ the mean of $`|f_x-f_y|^2`$ over $`\Omega`$ is at least $`\eta^2/2`$. Since $`|f_x-f_y|\le2`$, the mean of $`|f_x-f_y|`$ is at least $`\eta^2/4`$.

Put $`w=\eta^2/144`$, $`m=\lceil\log N/(8w)\rceil`$, and choose $`(\alpha_j,t_j)`$, $`j\le m`$, independently and uniformly in $`\Omega\times[-1,1]`$. Let $`P_x(j)=1`$ if $`f_x(\alpha_j)\ge t_j+w`$, $`P_x(j)=-1`$ if $`f_x(\alpha_j)\le t_j-w`$, and $`P_x(j)=0`$ otherwise. Then
```math
ℙ(P_x(j)=0)\le w,\qquadℙ(P_x(j)P_y(j)=-1)\ge\tfrac12\bigl(\tfrac{\eta^2}4-2w\bigr)=17w\quad(x\ne y).
```
Let $`a`$ be the number of $`x\in X`$ for which $`P_x`$ has no zero, and $`b`$ the number of pairs $`\{x,y\}`$ with $`P_x(j)P_y(j)\ne-1`$ for all $`j`$. Then $`𝔼\,a\ge N(1-w)^m\ge Ne^{-2wm}\ge0.98N^{3/4}`$ and $`𝔼\,b\le\frac{N^2}2e^{-16wm}\le\frac12`$. So some choice has $`a-b\ge\frac12N^{3/4}\ge N^{1/2}`$. Omitting one point of each of the $`b`$ pairs we get at least $`N^{1/2}`$ different vectors $`P_x\in\{-1,1\}^m`$.

By the lemma of Sauer and Shelah they realise all sign patterns on a set $`I'`$ with $`|I'|=v\ge1`$ and $`N^{1/2}\le(em/v)^v`$. As $`m\le\log N/(4w)`$, $`z=(\log N)/v`$ satisfies $`z\le2\log(ez/(4w))`$, so $`z\le C(\eta)`$. At least $`v/2`$ of the $`\alpha_j`$, $`j\in I'`$, are real parts, or at least $`v/2`$ are imaginary parts. Lemma 4 with $`h_j=t_j`$ and $`w'=w`$ gives $`q(T)\ge c_1w^2v/2`$. Hence $`\log N\le2C(\eta)\,q(T)/(c_1w^2)`$. □

(In 12 examples I also computed the two probabilities from the lengths of the intervals of $`t`$. The bound $`17w`$ is almost attained by a random family in the dual of $`𝔽_2^9`$.)

## 8. The rest of the note (one reading, outside my part)

I recomputed the following and found no error.

* *Lemma 7:* (b) $`\frac1{32}`$ and $`\frac1{16}`$; (d) with $`\lambda=\delta/4`$.
* *Proposition 8:* the minimax step; $`6\beta\eta=\frac{2\sqrt2}3c_*<c_*`$; the covering of $`Tℬ`$; $`\mathrm{vol}\,K_0\le e^{-4n}\mathrm{vol}\,ℬ`$; the averaging over translates in (5.6); $`4-\log4>2`$. I tested (5.6) in 400 random cases on finite cyclic groups (dimensions 2 and 4, floating point): the largest quotient is 0.9994. With a constant term, that is $`0\in S`$, it fails; so the hypothesis $`0\notin S`$ is needed, and it is present.
* *Sections 6 and 7:* $`S=((-\Lambda\cup\{0\})+\Psi)\cap S_\delta`$ is what Lemma 1 for (T) allows; $`|S|\le|\Psi|(f(Mm)+|\Phi|+1)`$; the growth argument (7.3).
* *Section 8:* Lemma 10 with $`N\ge512`$; $`\frac7{4999}+\frac{5000}{4999^2}<\frac1{512}`$; the chain of points. *Section 9:* the coefficients $`k_b(m)`$ and the last inequality.
* *Supplement and proposed text for the problem sheet:* no contradiction with Sections 1 to 3. That text claims nothing that is not proved in the note.

## 9. Files

Seven short programs are in the folder `checks/tilde-problem-all-groups-a/`; all assertions passed. A longer version of Section 7 is not published.
