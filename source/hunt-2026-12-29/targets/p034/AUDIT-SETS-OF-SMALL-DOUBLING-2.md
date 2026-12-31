*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-SETS-OF-SMALL-DOUBLING.md`: Sections 1 and 4 to 7, that is, Theorem 1, the corollaries, the remarks and the credits. Its verdict on this part is VALID WITH MINOR FIXES: no gap and no mathematical error, and no step of a proof has to be changed. The findings F1 to F7 concern sources and wording. F1 to F4 are carried out in the published version (F2: the two notes were published before this one, and the numbers that are quoted from them agree with the published versions). F5 to F7 concern a proposal for the problem sheet; the sheet has a shorter text of its own, in which these points do not occur. The optional remarks O1 to O6 are carried out, too. Section 7 contains a second proof of Lemma 1, a second derivation of the kernel in the proof of Theorem 1, and a second derivation of the estimate of q in the proof of Corollary 2. sha256 of the original report: 66aa7a048d37f5b15b47570c30c190fe0227bd1e4ec006143c4e2d74e4a7cf24.*

# Audit 2 of `NOTE-SETS-OF-SMALL-DOUBLING.md`: Sections 1 and 4 to 7

**Object.** The audited version of `NOTE-SETS-OF-SMALL-DOUBLING.md` ("the note"; 37577 bytes, sha256 `665a5ed32f97a8c79985d34a0b5035631429c81899c4384e6bf32279dc3a7e5f`) and a proposal for the text on the problem sheet ("the sheet"; the published sheet has another text). The hashes were checked. Numbers such as (4.1), Step 5 or Remark 3 are those of the note. [L] and [T] are the two background notes that it quotes. I have not looked at reports of other agents.

## 0. Verdict

| Item | Verdict |
|---|---|
| Lemma 1 | **VALID** |
| Theorem 1 (Theorem 2 being given) | **VALID** |
| Corollary 1 | **VALID** |
| Corollary 2, with (5.2) (Theorem 2 of [T] being given) | **VALID** |
| Corollary 3 | **VALID** |
| Remarks 1, 2, 4, 5 | **VALID** |
| Remark 3 | **VALID WITH MINOR FIXES** (F3, a missing credit) |
| Summary and Section 1 | **VALID** |
| Section 7 | **VALID WITH MINOR FIXES** (F1, F2, F4) |
| Proposed text for the sheet | **VALID WITH MINOR FIXES** (F5, F6, F7) |
| **My part as a whole** | **VALID WITH MINOR FIXES** |

I found no gap and no mathematical error. Every lemma, theorem, corollary and remark of my part is proved as stated (Theorem 2 and the results of [L] and [T] being given), and no step of a proof has to be changed. What has to be done before publication concerns wording and sources (F1 to F7). The main new information is that the example of Remark 3 and, for $`\Gamma=ℤ^d`$, Lemma 1 have known predecessors.

I read Sections 2 and 3 twice and recomputed their estimates. I found no error there, but the verdict on them belongs to the other auditor.

## 1. Findings

### To be done before publication

**F1. Section 7, first item, last sentence: unpublished notes (minor, must be changed).** "The idea of using the law of $`y+s-s'`$ in Step 5 is taken from unpublished notes of parallel work on the same question in this project." A reader of the public version cannot see these notes and cannot tell whether the proof depends on them. It does not: given (L1) to (L6), Section 3 is complete. Proposed text for the last two sentences of this item:

> New are the weights $`u_b`$, Step 0 and the transport of the measures in Step 5. The idea of taking the law of $`y+s-s'`$ there is due to another AI agent that worked on the same question in parallel: with two independent points $`s,s'`$ the squares $`|a(\chi,n)|^2`$ appear in (3.8), and (3.2) can be applied. The notes of that agent are not published; the proof in Section 3 is complete without them.

I cannot check who had the idea. The author has to confirm that part.

**F2. [L] and [T] are not public yet (organisation).** The proof of Theorem 2 uses (L1) to (L6), and Theorem 1 and the three corollaries depend on Theorem 2. Corollary 2, Remark 1 and Remark 5 also use [T]. At commit `cdf7d336` of the public repository (31 December 2026, 05:37 UTC) the folder `source/hunt-2026-12-29/targets/p034` contains neither `NOTE-LAYERED-SETS.md` nor `NOTE-TILDE-PROBLEM-ALL-GROUPS.md`. Both have to appear before the note or together with it, with the numbering that the note quotes. I compared the quotations with the versions with sha256 `e98a6d05…` ([L]) and `34b2d7b7…` ([T]); if a later version is published, the numbers have to be compared again. Version 1 also lacks the heading that the published notes of this collection have (who wrote the text, who audited it, no human check).

**F3. Remark 3: known examples are not named (credit, minor).** The example and its proof are right. But Sidon sets of this kind are known since 1959 at the latest:

- E. Hewitt, H. S. Zuckerman, *Some theorems on lacunary Fourier series, with extensions to compact groups*, Trans. Amer. Math. Soc. 93 (1959), 1–19, item 5.6: all numbers $`3^{2^{l+1}}+3^k`$ with $`2^l\le k<2^{l+1}`$, $`l\ge0`$.
- W. Rudin, *Trigonometric series with gaps*, J. Math. Mech. 9 (1960), 203–227, Section 2.5, Remark (3), formula (2.5.1): all numbers $`3^{4M}+3^{M+i}`$ with $`0\le i<M`$, $`M=2^m`$, $`m\ge0`$. Rudin also names an example of Stečkin, which I have not read.

Rudin's set has exactly the form of Remark 3: $`y_m=3^{4M}`$, $`H_m=\{3^{M+i}:0\le i<M\}`$, $`|H_m|=2^m`$, $`N_m=3^{2M-1}`$, $`N_m/y_m\to0`$, $`y_{m+1}/y_m\to\infty`$. The argument of these papers also proves Remark 3 in a few lines. Proposed text from "The set $`\Lambda=\bigcup_j(y_j+H_j)`$ is quasi-independent" to the end of the remark:

> The set $`\Lambda=\bigcup_j(y_j+H_j)`$ is quasi-independent, hence a Sidon set. Indeed, the exponents $`a_j+k`$ $`(j\ge1,\ 1\le k\le j)`$ are pairwise different and $`a_j+k<b_j`$, because $`a_j+j<b_j<a_{j+1}`$. Suppose that $`\sum_{j,k}n_{jk}(3^{b_j}+3^{a_j+k})=0`$ with finitely many $`n_{jk}\in\{-1,0,1\}`$ which are not all $`0`$, and let $`e`$ be the smallest exponent $`a_j+k`$ with $`n_{jk}\ne0`$. Then exactly one term of the sum is not divisible by $`3^{e+1}`$, a contradiction. Examples of this kind, with this proof, are due to Hewitt and Zuckerman (Trans. Amer. Math. Soc. 93 (1959), 1–19, 5.6) and to Rudin (J. Math. Mech. 9 (1960), 203–227, Section 2.5, Remark (3)); Rudin's set of all $`3^{4M}+3^{M+i}`$, $`0\le i<M`$, $`M=2^m`$, $`m\ge0`$, has the form considered here.

If the author prefers to keep his longer proof, the last sentence of this text is enough.

**F4. Lemma 1: a known result is not named (credit, minor).** Lemma 1 says that few points suffice to norm the polynomials with spectrum in $`A-A`$. For intervals of integers this is classical (Bernstein, Marcinkiewicz). For a finite set $`Q\subsetℤ^d`$ B. Kashin, S. Konyagin and V. Temlyakov proved the following (*Sampling discretization of the uniform norm*, arXiv:2104.01229v3, 13 December 2021, Theorem 2.1 and Proposition 3.1). Let $`V`$ be a trigonometric polynomial with $`\hat V=1`$ on $`Q`$ and at most $`M`$ further terms, where $`M\ge|Q|\ge2`$. Then there are at most $`C(d)M|Q|(\log M)^3`$ points $`\xi_i`$ with $`\|f\|_\infty\le6\|V\|_1\max_i|f(\xi_i)|`$ for all $`f\in C_Q`$. With $`Q=A-A`$ and the kernel $`V`$ of the note, for which $`\|V\|_1\le D^{3/2}`$ and which has at most $`|2A-2A|\le D^4|A|`$ terms, this gives Lemma 1 for $`\Gamma=ℤ^d`$, with a constant $`C(D)`$ that depends also on $`d`$. The note's proof is different after the choice of $`V`$. It is complete, and it covers all groups with constants that depend only on $`D`$. So only the source is missing. Proposed new item for Section 7:

> Lemma 1 is of a known type. For intervals of integers it is a classical theorem (S. N. Bernstein, J. Marcinkiewicz). For $`\Gamma=ℤ^d`$ it follows, with the kernel $`V`$ used here and with constants that depend also on $`d`$, from Proposition 3.1 of B. Kashin, S. Konyagin, V. Temlyakov, *Sampling discretization of the uniform norm*, arXiv:2104.01229v3 (2021), where further references are given.

**F5. Sheet, theorem (very minor).** "If $`A\subset\Gamma`$ is finite" should be "If $`A\subset\Gamma`$ is finite and nonempty". For $`A=\emptyset`$ the right side has no meaning.

**F6. Sheet, "Method", second and third sentence (minor).** Three things are missing. (i) $`T_w`$ has to depend measurably on $`w`$; otherwise the influence is not defined. (ii) $`X`$ was a subset of $`\Gamma`$ in the theorem and is now an arbitrary finite set. (iii) "the number of points which are needed to norm the polynomials with spectrum in $`A'`$": in general no finite set of points gives the maximum norm exactly. One has to fix a factor $`B\ge2`$, and $`K`$ depends on it. Proposed text for the two sentences:

> Let $`X`$ be a finite set, let $`T_w`$, $`w\in𝕋^X`$, be probability measures on $`G`$ which depend measurably on $`w`$, and call $`\int w_x\hat T_w(b)\,dw`$ the influence of the letter $`x\in X`$ on $`b\in\Gamma`$. Let $`B\ge2`$ and $`\beta>0`$. If $`A(\Lambda)=B_0(\Lambda)`$, then the number of letters which have an influence of modulus at least $`\beta`$ on $`K(\Lambda,L,B,\beta)`$ or more elements of a finite set $`A'\subset\Lambda`$ is $`0`$ or smaller than $`\frac1L\log n`$, where $`n`$ is the smallest number of points $`g_i\in G`$ with $`\|p\|_\infty\le B\max_i|p(g_i)|`$ for all polynomials $`p`$ with spectrum in $`A'`$.

**F7. Sheet, "Method", last sentence (minor).** $`q(A')`$ is not defined in the text. Proposed text:

> For (2) we also use the estimate $`|A'|\le C(\Lambda)\,q(A')^2`$ for finite $`A'\subset\Lambda\setminus\{0\}`$ from `NOTE-TILDE-PROBLEM-ALL-GROUPS.md`; here $`q(A')`$ is the largest number of elements of a quasi-independent subset of $`A'`$.

### Optional

**O1. Corollary 3: "bounded or tends to infinity" cannot be omitted.** The note does not say whether this hypothesis is needed. Proposed addition to Remark 3:

> The hypothesis that $`(|H_j|)`$ is bounded or tends to infinity cannot be omitted. Let $`y_j=3^{4j}`$, $`N_j=3^{2j}`$, $`H_j=\{3^{j+i}:0\le i<j\}`$ if $`j`$ is a power of $`2`$, and $`H_j=\{0\}`$ for all other $`j`$. Then $`\frac1j\log N_j=2\log3<4\log3=\frac1j\log y_j`$, and $`\Lambda`$ is contained in the union of $`\{3^{4j}:j\ge1\}`$ and Rudin's set. So $`\Lambda`$ is a Sidon set by Drury's theorem, but $`(|H_j|)`$ is not bounded.

**O2. Sources for facts that are used as well known.**

- The inequality of Plünnecke and Ruzsa: G. Petridis, *New proofs of Plünnecke-type estimates for product sets in groups*, arXiv:1101.3507v3 (2011), Theorem 1.2, for $`s+t\ge2`$. The cases $`s+t\le1`$ are trivial, since $`D\ge1`$.
- Sidon sets have at most $`C\log N`$ elements in every progression with $`N\ge2`$ terms (Remark 5): Rudin, as in F3, Theorem 3.6 and its corollary.
- Every Sidon set has (S): the public sheet of the problem quotes Pigno and Saeki, p. 90, for this.
- Pisier's theorem is used in Remark 1 but not named in Section 7.

**O3. Kahane's mesh condition.** For Sidon sets a related necessary condition is known since 1957. Proposed item for Section 7:

> A related necessary condition for Sidon sets is Kahane's mesh condition of 1957: $`|\Lambda\cap M|\le Ck\log(1+\sup(|n_1|+\dots+|n_k|))`$ for all finite sets $`M`$ of sums $`\sum_{j\le k}n_j\gamma_j`$, where the supremum is over the coefficients that occur. See J.-P. Kahane, *Mailles et ensembles de Sidon*, arXiv:0709.4383v1 (2007), (1.3); Théorèmes 2 and 3 there show that even much stronger conditions of this form do not imply the Sidon property.

Remark 1 is not contained in this condition. For $`m`$ translates of $`\{0,\dots,N\}`$ it gives only $`Km\le C(m+1)\log(N+2)`$.

**O4. The factor $`\log(2+\log|A|)`$ in the estimate of $`q`$.** The proof of Corollary 2 uses only that $`Q`$ is quasi-independent and that its elements have the form $`\sum_xn_xx+c`$ with $`n_x\in\{-1,0,1\}`$, $`|X|\le\log|A|`$ and $`c\in3A-3A`$. From this information the factor cannot be removed, even for $`c=0`$: for every $`k`$ there are $`k`$ integers $`\gamma_i`$ and a quasi-independent set of at least $`\frac14k\log_2k`$ sums $`\sum_in_i\gamma_i`$ with $`n_i\in\{-1,0,1\}`$ (Kahane, as in O3, Théorème 1). One sentence on this would fit at the end of Remark 5.

**O5. Groups of bounded exponent.** If `NOTE-BOUNDED-EXPONENT.md` is published (it states that for these groups (S) implies the Sidon property; I have not checked it), Remark 5 should refer to it. For these groups Remark 1 then gives more than Corollary 2.

**O6. Smaller points.** Remark 2: $`\Lambda_0`$ contains $`\{16^j:K\le j<2K\}+\{2^i:0\le i<K\}`$ for every $`K`$, so (S) fails already by (L2). Sheet, (3): add "$`N_j\ge1`$", as in the note. Sheet: the usual sentence "We did not find these results in the sources that we could read" could be added; my search agrees with it.

## 2. Section 1 of the note

- **Theorem 1 for subgroups.** $`|A+A|\le|A|`$ means that $`A`$ is a coset of a finite subgroup $`W`$. Then $`A-A=2A-2A=W`$, and the statement is Corollary E1 of [L].
- **Intervals.** For $`A=\{0,\dots,N\}`$ we have $`|A+A|=2N+1\le2|A|`$. In the example after Corollary 2, $`y\in y_i+A-A`$ gives $`[y,y+N)\subset[y_i-N,y_i+2N)`$, an interval of length $`3N`$.
- **"Corollary 2 gives more than Corollary 1"** is right after $`K`$ has been enlarged. Choose $`n_0(\varepsilon,C)`$ with $`C(\log n\cdot\log(2+\log n))^2\le n^\varepsilon`$ for $`n\ge n_0`$. For $`|A|<n_0`$ a number $`K\ge n_0`$ excludes every translate. For $`|A|\ge n_0`$ (1.1) gives at most $`|A|^\varepsilon`$ translates of $`A-A\subset2A-2A`$.
- **Examples after Corollary 3.** $`|y_j|\ge\varrho^{j-1}`$, so the lower limit is at least $`\log\varrho>0`$. If $`\log N_j=o(j)`$, the upper limit is $`0`$. If $`\log N_j=O(j)`$ and $`|y_{j+1}/y_j|\to\infty`$, the upper limit is finite and the lower limit is $`\infty`$.
- **"In particular" after Theorem 2.** $`T^1_v`$ is a probability measure, because the functional is positive and has the value $`1`$ at the function $`1`$. By Fubini's theorem $`v\mapsto\hat T^1_v(\chi)`$ is measurable, and the influences of the letters in $`X_1`$ do not change. With $`A_x=\{b\in A:|a(b,x)|\ge\beta\}`$ and $`z_x=0`$ Theorem 2 gives $`L|X_1|<n_B(\bigcup A_x)\le n_B(A)`$.
- **Theorem E of [L] as a special case.** The Haar measure $`J`$ of $`\Gamma_1^\perp`$ has $`\hat J=1`$ on $`\Gamma_1`$ and $`\hat J=0`$ elsewhere. So $`T_w`$ has mass $`1`$ if $`X`$ is quasi-independent modulo $`\Gamma_1`$, and $`a(x+h,x)=\frac12\hat J(h)=\frac12`$. For $`B=2`$ the number $`n_B`$ is the norming number of [L]. Right.

## 3. Section 4 of the note

### Lemma 1

- **Plünnecke–Ruzsa.** The exponent $`s+t`$ is right for finite sets in every abelian group (O2). It is used for $`2A-A`$ here and for $`3A-2A`$ and $`A-A`$ in (5.2).
- **Kernel.** $`\hat V(\chi)=|A|^{-1}|\{(a,c)\in A\times(2A-A):c-a=\chi\}|`$. For $`\chi\in A-A`$ every $`a\in A`$ gives $`a+\chi\in2A-A`$, so $`\hat V(\chi)=1`$. By the Cauchy–Schwarz inequality $`\|V\|_1\le|A|^{-1}(|A||2A-A|)^{1/2}\le D^{3/2}`$. As $`\hat V\ge0`$, $`\|V\|_\infty\le\sum\hat V=|2A-A|\le D^3|A|`$.
- **$`L^r`$ argument.** $`r=\log(3|A|)\ge\log6>1`$. Hölder's inequality for $`|V|\,ds`$ gives $`(D^3|A|)^{1/r}(D^{3/2})^{1-1/r}\le eD^{9/2}`$, because $`|A|^{1/r}\le e`$.
- **Net.** $`|U_q|\ge C_1^{-r}-(2C_1)^{-r}\ge(2C_1)^{-r}`$, as $`r\ge1`$. The real dimension of $`C_H`$ is $`2|H|`$, so there is a $`\frac1{4C_1}`$-net with at most $`(1+8C_1)^{2|H|}`$ elements. The choice of $`k`$ makes the sum of the failure probabilities smaller than $`1`$. Then $`\max_i|q(g_i)|\ge\frac1{2C_1}-\frac1{4C_1}`$ on the whole unit sphere.
- **Constants.** $`C_1`$ depends only on $`D`$, and $`(2C_1)^r=(3|A|)^{\log(2C_1)}`$. So $`\log k\le C(D)\log|A|`$ for $`|A|\ge2`$, also for $`|A|=2`$. $`B=4C_1>2`$.

A second proof is in Section 7, (A).

### Theorem 1

- **$`J`$ and (4.1).** $`\hat J(\chi)=|E\cap(E+\chi)|/|E|`$ with $`E=A+A`$. It is different from $`0`$ exactly on $`E-E=2A-2A`$. For $`h=a-a'`$ both $`E`$ and $`E+h`$ contain $`A+a`$, so $`\hat J(h)\ge|A|/|A+A|\ge1/D`$.
- **(4.2) and the mass.** The factor of $`x`$ is $`1+\frac12\overline{w_x}x+\frac12w_x\overline x`$, which gives the coefficient $`2^{-|n|}w^{-n}`$. $`\hat T_w(0)=\sum_n2^{-|n|}w^{-n}\hat J(-\sum n_xx)=1`$, because $`\sum n_xx\in2A-2A`$ only for $`n=0`$. This is the only place where the hypothesis on $`X`$ is used, and it is exactly what is needed (Section 7, (B)).
- **Influences.** Integration against $`w_x`$ leaves only $`n=e_x`$, so $`a(b,x)=\frac12\hat J(b-x)\ge\frac1{2D}`$ for $`b\in x+A-A`$.
- **Hypotheses of Theorem 2.** $`A_x=\Lambda\cap(x+A-A)`$ is finite with at least $`K`$ elements, $`z_x=x`$, $`\bigcup(A_x-x)\subset A-A`$, $`C(D)L\ge1`$, $`B(D)\ge2`$, $`\beta=\frac1{2D}\le\frac12`$. All are satisfied. The result is $`C(D)L|X_0|<n_B(A-A)\le C(D)\log|A|`$, so $`|X_0|<\frac1L\log|A|`$.
- **Special cases.** For $`|A|=1`$ the sets $`x+A-A`$ have one element and $`K\ge2`$, so $`X_0=\emptyset`$. For $`X_0=\emptyset`$ there is nothing to prove; Theorem 2 is applied only for $`X_0\ne\emptyset`$.
- **Dependence.** $`K`$ depends on $`\Lambda`$, $`C(D)L`$, $`B(D)`$ and $`\beta(D)`$, hence only on $`\Lambda,L,D`$.

## 4. Section 5 of the note

### Corollary 1

- $`L=\log3/\varepsilon\ge\log3>1`$, because $`\varepsilon\le1`$. $`y+A=(y+a_0)-a_0+A\subset(y+a_0)+A-A`$, so Theorem 1 applies to finite subsets of $`Y+a_0`$.
- By Theorem 1 the finite subsets of $`Y+a_0`$ that are quasi-independent modulo $`2A-2A`$ have bounded size. So a largest one, $`X`$, exists even if $`Y`$ is infinite.
- (5.1): for $`y'\in X`$ take $`n=e_{y'}`$. For $`y'\notin X`$ the relation contains $`y'`$ with coefficient $`\pm1`$, otherwise it would be a relation of $`X`$. As $`2A-2A`$ is symmetric, one can solve for $`y'`$.
- $`3^{|X|}\le3^{\log|A|/L}=|A|^\varepsilon`$. For $`|A|=1`$ $`Y=\emptyset`$, because $`K\ge2`$. For $`\log|A|<L`$ we get $`X=\emptyset`$ and one translate.

### (5.2)

$`|T||A|\le|3A-2A|\le D^5|A|`$. By maximality $`2A-2A\subset T+A-A`$, and by induction $`sA-sA`$ is contained in the set of all $`\tau_1+\dots+\tau_{s-1}+a-a'`$. A sum of $`s-1`$ elements of $`T`$ is determined by $`|T|`$ multiplicities in $`\{0,\dots,s-1\}`$, so there are at most $`s^{|T|}`$ of them. With $`|A-A|\le D^2|A|`$ this is (5.2), also for $`s=1`$.

### Corollary 2

- The proof of Corollary 1 with $`L=1`$ gives $`X`$ with $`|X|\le\log|A|`$. For $`b=y_i+a`$ we have $`b=(y_i+a_0)+(a-a_0)`$, so $`c\in2A-2A+A-a_0\subset3A-3A`$.
- As the translates are disjoint, $`|E|\ge Km\ge2`$, so $`E\setminus\{0\}\ne\emptyset`$ and $`q\ge1`$. $`K`$ is used only through Theorem 1 and through $`K\ge2`$. So $`K=K(\Lambda,D)`$, without a circle.
- The $`2^q`$ subset sums are different, since the difference of two of them has coefficients in $`\{-1,0,1\}`$. Their coefficients satisfy $`|l_x|\le q`$, and $`c\in3qA-3qA`$, because $`0\in3A-3A`$.
- The displayed estimate is right. As $`2q+1`$ and $`3q`$ are at most $`(q+2)^2`$ and $`\log|A|\ge\log2`$, it gives $`q\le C_1\log|A|\log(2+q)`$, where $`C_1`$ depends only on $`D`$. Both cases are right: $`2+u^2\le(2+u)^2`$ for $`u=\log|A|`$, and $`q\le C_1q^{1/2}\log(2+q)`$ bounds $`q`$.
- Theorem 2 of [T] is stated for every discrete abelian group $`\Gamma`$, every $`\Lambda`$ with (S) and all finite subsets of $`\Lambda\setminus\{0\}`$. Its constant depends only on $`\Lambda`$. So its hypotheses hold for $`E\setminus\{0\}`$, and the constant does not depend on $`E`$.
- Second statement: by (1.1) the disjoint families in $`Y`$ have bounded size, so a largest one exists. Then $`y+A`$ meets some $`y_i+A`$, and $`y\in y_i+A-A`$. For $`Y=\emptyset`$ take $`m=0`$.

A second derivation of the estimate for $`q`$ is in Section 7, (C).

### Corollary 3

- **(5.3).** $`N_j\ge1`$ gives an upper limit $`\ge0`$, and it is finite because it is smaller than the lower limit. If the lower limit is $`\infty`$, every finite $`c'>c`$ can be used.
- **(a).** For $`j\ge j_1`$ the set is covered by at most $`k`$ sequences $`y_j+h_j`$. From $`|h_j|\le e^{-(c'-c)j}|y_j|`$ it follows for large $`j_1`$ that $`y_j+h_j`$ has the sign of $`y_j`$ and that $`|y_{j'}+h_{j'}|\ge\varrho^{1/2}|y_j+h_j|`$ for $`j<j'`$. So $`h_j`$ cannot change the order, and the signs of $`y_j`$ and $`h_j`$ do not matter. The positive and the negative elements form Hadamard sequences (or finite sets), and Drury's theorem on finite unions finishes the proof.
- **(c), order of the choices.** $`c,c'`$, then $`\kappa`$, $`r`$, $`L\ge2`$, $`K=K(\Lambda,L,2)`$, then $`j_1`$. Nothing is used before it is chosen.
- **(c), the set $`X`$.** It has $`\lceil\kappa j_1/r\rceil`$ elements. $`N`$ is the maximum over the whole window, so $`y_j+H_j\subset y_j+A-A`$ for $`y_j\in X`$. The moduli grow at least by the factor $`\varrho^r\ge3`$, so $`|\sum n_xx|\ge\frac12|y_{j_1}|\ge\frac12e^{c'j_1}>2N`$ for large $`j_1`$, because $`c'>c(1+\kappa)`$. Hence $`X`$ is quasi-independent modulo $`[-2N,2N]`$.
- **(c), end.** $`\log(N+1)\le c(1+\kappa)j_1+\log2`$, and Theorem 1 gives $`\kappa j_1/r\le\kappa j_1/(2r)`$, a contradiction.
- **"Bounded or tends to infinity"** is used only in (c), to have $`|H_j|\ge K`$ for all $`y_j\in X`$ at once. It is not used in (a) and (b). It cannot be omitted (O1).

## 5. Section 6 of the note

1. **Right.** $`K\ge2`$ gives $`K-1\ge K/2`$. The number of vectors $`(|Q'\cap Q_i|)_i`$ is at most $`\prod(1+|Q_i|)\le(1+|Q|/m)^m`$. The vector determines $`s`$, and $`|sA|\le|sA-sA|`$. The term $`m\log(1+|Q|/m)`$ is at most $`\frac14|Q|+Cm`$ and can be absorbed. $`S`$ enters only through $`c_1S^{-2}`$, and this is the form of the constant in [T], in the paragraph after Theorem 2. For $`K\ge4C'c_1^{-1}S^2`$ the term $`C'm`$ is absorbed.
2. **Right.** $`\sum_{i<j}(16^i+2^{i-1})\le\frac1{15}16^j+2^{j-1}<16^j`$, so representatives of different blocks are quasi-independent. Inside a block $`|\sum n_i2^i|<2^j<16^j`$ gives $`\sum n_i=0`$ and $`\sum n_i2^i=0`$, and then $`n=0`$, because $`2^i`$ is larger than the sum of all smaller powers of $`2`$.
3. **Right, every inequality.** $`i3^{b_i}+\frac323^{a_i+i}\le3^{3b_i}`$; $`\sum_{i<j}3^{3b_i}<\frac123^{a_j}`$, also for $`j=1`$, where the sum is empty; $`3^{b_j}<2\cdot3^{a_j+j}`$ is false, since $`b_j=10(a_j+j)`$; the last sum is larger than $`\frac123^{a_j+k}`$. A shorter proof is in F3.
4. **Right.** $`\int w\,\frac12(1+\sigma\,\mathrm{Re}\,w)\,dw=\frac\sigma4`$, and each of the other factors gives $`\frac12`$. So the influences are $`\frac12a(b,x)`$, and $`T_w`$ is a probability measure.
5. **Right.** (1.1) and [T], Corollary 3 (b), are quoted correctly, and the two open points are stated as open.

## 6. Section 7, the summary and the sheet

- **Numbers of the quoted results.** (L1) = [L], Lemma 0.1; (L2) = Lemma 4.3; (L3) = Lemma 2.1; (L4) = Lemma 2.2 (b); (L5) = Lemma 4.1; (L6) = (0.3); Theorem E, Corollary E1; [T], Theorem 2, the paragraph after it, and Corollary 3. All numbers and hypotheses are right. (L6) is stated for $`|u_i|\le1`$ instead of $`|u_i|=1`$, with a correct reason.
- **How much is repeated.** The facts (L1) to (L6) are quoted without proof. Steps 1 to 4 and 6 follow the proof of Theorem E. Corollary E1 is the case $`D=1`$ of Theorem 1, and Theorem E is a special case of Theorem 2 up to the value of $`K`$. The note says all this. No result of [L] or [T] is presented as new.
- **Too strong claims.** I found none in the summary and in Section 1. "For every $`\varepsilon>0`$" (summary, sheet) agrees with "$`\varepsilon\in(0,1]`$" (Corollary 1), because for $`\varepsilon>1`$ the number for $`\varepsilon=1`$ can be used.
- **Sheet.** The theorem is Theorem 1. (1) is Corollary 1. (2) is Corollary 2 with its example, and for Sidon sets Remark 1. (3) is Corollary 3. "Method" is Theorem 2 with its special case, and "Not settled" agrees with Remark 5. The last line has the right public file name. Only F5, F6 and F7 have to be corrected.
- **Bibliographic data.** Math. Z. 141 (1975), 83–91, agrees with Crossref.

## 7. Second derivations

### (A) Lemma 1 by second moments, without $`L^r`$ norms and without a net

Let $`S=2A-A`$ and $`N=|S|\le D^3|A|`$. Then $`A\subset S`$ and $`(A-A)+A\subset S`$. Let $`k=4N^2`$, let $`g_1,\dots,g_k`$ be independent and uniformly distributed on $`G`$, and let $`M=(M_{st})_{s,t\in S}`$ with $`M_{st}=\frac1k\sum_i(s-t)(g_i)`$. The diagonal entries are $`1`$, and $`𝔼|M_{st}|^2=\frac1k`$ for $`s\ne t`$. So $`𝔼\|M-I\|_{HS}^2=N(N-1)/k<\frac14`$, and we can fix points with $`\|M-I\|\le\frac12`$, that is
```math
\tfrac12\|f\|_2^2\le\frac1k\sum_i|f(g_i)|^2\le\tfrac32\|f\|_2^2\qquad(f\in C_S).
```
Let $`q\in C_{A-A}`$, $`|q(g_0)|=\|q\|_\infty`$, $`h(g)=|A|^{-1}\sum_{a\in A}a(g-g_0)`$ and $`f=qh`$. Then $`h\in C_A\subset C_S`$, $`f\in C_S`$, $`h(g_0)=1`$ and $`\|h\|_2^2=|A|^{-1}`$. Hence
```math
\|q\|_\infty^2=|f(g_0)|^2\le N\|f\|_2^2\le\frac{2N}k\sum_i|q(g_i)h(g_i)|^2\le2N\max_i|q(g_i)|^2\cdot\tfrac32|A|^{-1}\le3D^3\max_i|q(g_i)|^2 .
```
So $`n_B(A-A)\le\log(4N^2)\le2\log|A|+6\log D+\log4`$ with $`B=2D^{3/2}`$. $`\square`$

Only $`|2A-A|\le D^3|A|`$ is used. (Applied to $`tA`$ and $`q^t`$ with a large $`t=t(D)`$, and with (5.2), the same argument gives Lemma 1 with $`B=2`$. So the parameter $`B`$ could be dropped from the note. This is not necessary.)

### (B) The kernel in the proof of Theorem 1, the step that I find most critical

All hypotheses on $`A`$ and $`X`$ are used at this place. On $`G\times𝕋^{X_0}`$ consider the density
```math
R(g,w)=j(g)\prod_{x\in X_0}\bigl(1+\mathrm{Re}(\overline{w_x}\,x(g))\bigr)\ge0,
```
where $`j`$ is the density of $`J`$. Integration over $`w`$ gives $`j(g)`$. So $`R`$ is a probability density, $`g`$ has the law $`J`$, and for given $`g`$ the $`w_x`$ are independent with $`𝔼[w_x\,|\,g]=\frac12x(g)`$. The density of $`w`$ is
```math
\int R(g,w)\,dg=\sum_{n\in\{-1,0,1\}^{X_0}}2^{-|n|}w^{-n}\hat J\Bigl(-\sum_xn_xx\Bigr).
```
It is constant $`1`$ if and only if $`\sum n_xx\notin\,\mathrm{supp}\,\hat J=2A-2A`$ for all $`n\ne0`$, that is, if and only if $`X_0`$ is quasi-independent modulo $`2A-2A`$. In this case $`T_w`$ is the conditional law of $`g`$ for given $`w`$, hence a probability measure for every $`w`$, and
```math
a(b,x)=𝔼\bigl[w_x\overline{b(g)}\bigr]=\tfrac12\int x\,\overline b\,dJ=\tfrac12\hat J(b-x)\ge\frac1{2D}\qquad(b-x\in A-A).
```
This confirms (4.2) and the influences without the expansion of $`\hat T_w`$. It also shows that the modulus $`2A-2A`$ is the right one for this $`J`$. $`\square`$

### (C) The estimate of $`q`$ in Corollary 2, without subset sums and without (5.2)

Let $`X`$, $`Q`$, $`q=|Q|`$ be as in the proof, and $`n=|X|\le\log|A|`$. For $`b\in Q`$ write $`b=\sum_xl(b)_xx+c(b)`$ with $`l(b)\in\{-1,0,1\}^X`$ and $`c(b)\in3A-3A`$, and put $`b'=(c(b),l(b))\in\Gamma\timesℤ^X`$, the dual group of $`G\times𝕋^X`$. The homomorphism $`(c,l)\mapsto c+\sum_xl_xx`$ maps $`b'`$ to $`b`$. So the $`b'`$ are pairwise different, and they form a quasi-independent set.

For $`n\ge1`$ take on $`G\times𝕋^X`$ the probability density $`k(g,w)=J_4(g)\prod_xF(w_x)`$ with $`J_4=|4A|^{-1}|\sum_{\gamma\in4A}\gamma|^2`$ and the Fejér kernel $`F(z)=\sum_{|l|<2n}(1-\frac{|l|}{2n})z^l`$. For $`n=0`$ take $`k=J_4`$. If $`h=u-v`$ with $`u,v\in3A`$, then $`4A`$ and $`4A+h`$ contain $`A+u`$, so $`\hat J_4(h)\ge|A|/|4A|\ge D^{-4}`$. Moreover $`(1-\frac1{2n})^n\ge\frac12`$. Hence
```math
\hat k(b')\ge\delta:=\tfrac12D^{-4}\quad(b\in Q),\qquad\sup k\le D^4|A|(2n)^n .
```
Let $`f=\sum_{b\in Q}\mathrm{Re}\,b'`$, $`\lambda\ge0`$, and let $`m`$ be the Haar measure of $`G\times𝕋^X`$. By convexity $`e^{\lambda\mathrm{Re}\,b'}\le\cosh\lambda+\sinh\lambda\,\mathrm{Re}\,b'`$. As the $`b'`$ are quasi-independent, multiplication and integration give $`\int e^{\lambda f}dm\le(\cosh\lambda)^q\le e^{\lambda^2q/2}`$. By Jensen's inequality for the probability measure $`k\,dm`$
```math
e^{\lambda\delta q}\le\exp\Bigl(\int\lambda f\,k\,dm\Bigr)\le\int e^{\lambda f}k\,dm\le\sup k\cdot e^{\lambda^2q/2}.
```
For $`\lambda=\delta`$ this is $`\frac12\delta^2q\le\log\sup k`$, and therefore
```math
q\le8D^8\bigl(4\log D+\log|A|+n\log(2n)\bigr)\le C(D)\log|A|\cdot\log(2+\log|A|)
```
(for $`n=0`$ without the last term in the brackets). $`\square`$

## 8. Attempts to break the statements, and tests

I looked for counterexamples and for forgotten cases. None of these attempts succeeded.

- **Elements of order 2 in $`X`$.** In (4.2) the terms $`n_x=1`$ and $`n_x=-1`$ are counted separately, also if $`2x=0`$. Against $`w_x`$ only $`n=e_x`$ remains. So the influences are right in this case, too.
- **Degenerate $`X`$.** If $`x\in2A-2A`$, or $`x-x'\in2A-2A`$ for $`x\ne x'`$, then $`X`$ is not quasi-independent modulo $`2A-2A`$. So such sets are excluded, and the sets $`x+A-A`$, $`x\in X`$, are pairwise disjoint.
- **Degenerate $`\Lambda`$.** If $`\Lambda`$ is finite, every $`K>|\Lambda|`$ with $`K\ge2`$ works in all statements. $`0\in\Lambda`$ does no harm; in Corollary 2 it is removed and counted by the summand $`1`$.
- **Corollary 3.** The sets $`y_j+H_j`$ may overlap for small $`j`$, and $`(N_j)`$ need not be monotone. Both are covered: (a) splits off a finite set, and (c) uses the maximum of the $`N_j`$ in the window.
- **Quasi-independent sets with many full translates.** Let $`R=3^{n+2}`$, $`A=\{0,\dots,3^n\}`$, $`m=\lfloor(n+1)/K\rfloor`$, and let $`S_1,\dots,S_m\subset\{0,\dots,n\}`$ be disjoint sets with $`K`$ elements. The set of all $`R^i+3^s`$, $`1\le i\le m`$, $`s\in S_i`$, is quasi-independent by the argument in F3, $`X=\{R,\dots,R^m\}`$ is quasi-independent modulo $`2A-2A`$, and all $`m\approx\log|A|/(K\log3)`$ letters have $`K`$ elements. This agrees with Theorem 1, and it shows that for a fixed $`K`$ the order $`\log|A|`$ of the bound is right. If one puts suitable blocks of this kind, for all $`K`$ and with pairwise different exponents $`s`$, into one set, one gets a Sidon set for which the number $`K`$ of Theorem 1 has to grow at least linearly in $`L`$.

The programs are in the folder `checks/sets-of-small-doubling-2/`. They are checks for small parameters and not proofs. No test contradicts the note.

- **Remark 2** (exact integers, `test_remarks.py`): blocks 1 to 5, 15 elements, all 32767 nonempty subsets $`A'`$. $`|A'|\le q(A')^2`$, $`q(A')\ge|I|`$ and $`q(A')\ge\max|A'_j|`$ hold. The disjoint translates were checked for $`K\le8`$, $`j\le38`$, the inequalities for $`j<200`$.
- **Remark 3** (exact integers, `test_remarks.py`): all coefficient vectors for $`j\le3`$; by a recursion on digits and carries, only $`n=0`$ for the first 9 blocks (45 elements). As a control the recursion was compared with direct enumeration for 400 random choices of exponents; 92 of these sets have nontrivial relations, and all counts agree. The inequalities of the text hold for all indices tested (exactly for $`i\le2`$, through the exponents for $`j\le13`$).
- **Examples of F3, O1, O4** (exact integers, `test_examples.py`): Rudin's set has only the trivial relation for its first 15 elements; the exponents in Remark 3 are pairwise different for $`j<40`$; the example of O1 satisfies its hypotheses for $`j<70`$; Kahane's construction gives 3, 8, 20 quasi-independent sums for $`k=2,4,8`$.
- **Lemma 1, (5.2)** (`test_lemma1.py`): 64 sets $`A`$ in 8 finite groups; Plünnecke–Ruzsa in 1408 cases, (5.2) in 384 cases, $`\|q\|_\infty\le C_1\|q\|_r`$ for 1152 polynomials (largest ratio of the two sides 0.72), and proof (A) with random points (largest ratio 0.58). `test_kkt.py`: the properties of $`V`$ that F4 uses, for 400 sets of integers. `test_powers.py`: the remark after (A), 540 cases.
- **Theorem 1** (`test_kernel.py`): 31 examples with $`|X|=2,3`$; support of $`\hat J`$, (4.1), (4.2), positivity, mass, influences and the formula of (B) hold. Control: if $`X`$ is quasi-independent but not modulo $`2A-2A`$, the mass of $`T_w`$ is wrong, as (B) predicts. The formula (3.8) agrees with the law of $`y+s-s'`$ up to $`10^{-14}`$.
- **The quasi-independent sets with many full translates** (exact integers, `test_sharp.py`): 77 cases with $`n<12`$, and one set with four blocks.
- **Corollaries 2 and 3** (`test_q.py`): 360 configurations in $`ℤ`$, $`ℤ^2`$ and $`ℤ_2^9`$ with $`q\le11`$; the count in the note and the inequality $`\frac12\delta^2q\le\log\sup k`$ of (C) hold. For four choices of $`(\varrho,c)`$ the contradiction in (c) appears for all tested $`j_1`$ above a threshold.

## 9. Literature

I searched for (S), under the names $`A(E)=B_0(E)`$ and Riesz sets of type 0, and for Sidon sets together with intervals, progressions, translates and sets of small doubling.

- **On (S)** I found nothing about translates, intervals or progressions. Section 6 of Bourgain's preprint IHES/M/85/11 (Lemma 6, Propositions 14 to 16) has no such statement.
- **On Sidon sets and progressions**: Rudin 1960, Theorem 3.6 (one progression); Kahane's mesh condition (O3). I found no statement like Remark 1 on many translates.
- **On sets of small doubling**: T. Schoen, I. D. Shkredov, *Additive dimension and a theorem of Sanders*, arXiv:1404.2044v1 (8 April 2014), Theorem 1 (Sanders): if $`|A+B|\le K|A|`$, then every dissociated subset of $`B`$ has at most $`CK\log|A|`$ elements ("dissociated" there is quasi-independent). With Pisier's theorem this bounds $`|\Lambda\cap A|`$ by $`C(\Lambda)K\log|A|`$ for a Sidon set $`\Lambda`$ and one translate. It does not bound the number of translates.
- **On the example of Remark 3 and on Lemma 1**: F3 and F4.

## 10. What I did not check

- The proof of Theorem 2 was read and recomputed, but not audited to the same depth as my part. [L] and [T] were taken as given; I compared only the quotations.
- I have not read these sources: Kahane 1957, Stečkin, Drury, Pigno–Saeki 1975, Bourgain 1984 (only its review), Pisier's papers, and Rodríguez-Piazza's appendix on the mesh condition in the book of Li and Queffélec (not freely available). For Pisier's theorem I rely on [T].
- Rudin 1960 and Hewitt–Zuckerman 1959 were read in text versions supplied by a search service, not in the journal. The page numbers are those of Crossref. The sites of the Indiana University Mathematics Journal, of zbMATH and of the American Mathematical Society did not answer or refused the request, and I did not retry them.
