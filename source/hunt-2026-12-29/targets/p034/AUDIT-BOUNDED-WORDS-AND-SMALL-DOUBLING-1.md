*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-BOUNDED-WORDS-AND-SMALL-DOUBLING.md`: Sections 1, 4, 5 and 6, that is, the deduction of Theorem 1 from Theorem 2, the corollaries, the remarks and the credits, and Section 3 as second reader. The verdict on this part is VALID WITH MINOR FIXES: no gap was found, and no step of a proof had to be changed. The findings, on wording and credits, are carried out in the published version; F2 and F6 concern a text that was proposed for the problem sheet, and the sheet has a shorter text without these sentences. The optional points are carried out, too: O1 is Remark 4 of the note, and for O3 the note refers to Section 7 of the two reports. Section 7 contains second derivations of two steps, the bound for quasi-independent sets in the proof of Corollary 2 (A) and the lower bound for the influences in Step 3 of the proof of Theorem 2 (B), and finite sets which show that for r ≥ 2 the new statements do not follow from those of the earlier notes (C). sha256 of the original report: f39de86d12b23454846f9c65edf771be53188d7eeba476bb0566e77734bbb435.*

# Audit of Sections 1, 4, 5, 6 and of the sheet text (and, as second reader, of Section 3) of "Sets with A(Λ) = B₀(Λ): words of bounded length with perturbations from a set of small doubling"

Auditor 1 of 2, an AI agent. Object ("the note"): `NOTE-BOUNDED-WORDS-AND-SMALL-DOUBLING.md` (27218 bytes, sha256 `5b05e873274409474921e0cafed905234d3c685bfc4a6932585a68d740f1167b`) and the text that was proposed for the problem sheet (940 bytes, sha256 `1f795744295c97d6c9b57b1df2f5ce25b54b9e7003e5c84e5167c310accc9887`). Both hashes were checked. [D], [L], [N], [T] are the four notes which the note quotes under these names. I have not looked at other reports on this text.

## 0. Verdict

| Item | Verdict |
|---|---|
| Theorem 2: proof in Section 3, Steps 1 to 5 (second reader; Section 2 being given) | **VALID** |
| Theorem 1: deduction from Theorem 2 | **VALID** |
| Special cases (a), (b), and the case of a subgroup with its Haar measure | **VALID** |
| Corollary 1 | **VALID** |
| Corollary 2 (Theorem 2 of [T] being given) | **VALID** |
| Corollary 3 (Corollary 3 (b) of [T] being given) | **VALID** |
| Text after Corollary 3 | **VALID WITH MINOR FIXES** (F3, a credit) |
| Remark 1 | **VALID WITH MINOR FIXES** (F4, a credit) |
| Remark 2 | **VALID WITH MINOR FIXES** (F5, wording) |
| Remark 3 | **VALID** |
| Section 6 | **VALID WITH MINOR FIXES** (F3, F4) |
| Summary | **VALID WITH MINOR FIXES** (F1, wording) |
| Sheet text | **VALID WITH MINOR FIXES** (F2, F6) |
| **My part as a whole** | **VALID WITH MINOR FIXES** |

I found no gap and no mathematical error. Every theorem, corollary and remark of my part is proved as stated, and no step of a proof has to be changed. The findings concern wording and credits.

I also read Section 2 (Proposition 1, Lemma 1) twice and compared it with Section 3 of [D]. I found no error there, but the verdict on it belongs to the other auditor.

**Answer to the first question:** yes, every conclusion is a real restriction. The set of all $`3^i+3^j`$, $`0\le j<i`$, violates the conclusions of Theorem 1 and of Corollaries 1, 2 and 3 for every $`r\ge1`$. Moreover, for $`r\ge2`$ the new statements do not follow from the conclusions of [N], [D] and [T] (Section 1 and Section 7 (C) below).

## 1. The first question: which sets violate the conclusions?

**One set that violates all of them.** Let $`\Lambda_1=\{3^i+3^j:0\le j<i\}`$. For $`m\ge1`$ let $`N=\frac12(3^m-1)`$ and $`A=\{0,\dots,N\}`$. So $`D=2`$ is admissible, $`\log|A|\le m\log3<1.1\,m`$, and $`A-A`$ is the set of all sums $`\sum_{j<m}n_j3^j`$ with $`n_j\in\{-1,0,1\}`$. For every $`i\ge m`$ the $`m`$ elements $`3^i+3^j`$, $`0\le j<m`$, of $`\Lambda_1`$ lie in $`3^i+A-A`$.

- *Theorem 1.* Let $`B=\{3^i:m\le i<4m\}`$, $`B_0\subset B`$ and $`|B_0|\le\log|A|`$. Then $`B\ne B_0`$. By the uniqueness of the expansion at least $`m\,|B\setminus B_0|`$ elements of $`\Lambda_1\cap([B]_1+A-A)`$ are not in $`[B_0]_r+A-A`$, for every $`r\ge1`$. So for $`D=2`$ (and hence for every $`D\ge2`$) the conclusion fails for all $`r\ge1`$, $`L\ge1`$, $`K\ge1`$: take $`m>K`$.
- *Corollary 1.* Let $`t=4m`$. A set $`I`$ of at most $`\varepsilon m\le m`$ places leaves at least $`2m`$ places, that is, at least $`2m^2`$ elements. This is more than $`K(t-m)=3Km`$ for $`m>\frac32K`$.
- *Corollaries 2 and 3.* Let $`t=m^2`$ and $`B=\{3^i:m\le i<t\}`$. There are at least $`m(m^2-m)`$ elements, but the bounds are at most $`C(m^2+1.21\,m^2)`$ and $`2Cm^2`$.

**The squares** violate Corollary 3 for every $`r`$ ($`t=m^2`$), because $`[-N,N]`$ contains at least $`\sqrt N\ge3^{(m-1)/2}`$ squares. They violate Theorem 1 for $`D=2`$, $`L=4\log3`$ and every $`r\ge1`$, too: for $`m\le i<\frac32m`$ the interval $`3^i+[-N,N]`$ contains at least $`N3^{-i/2}-1\ge3^{m/4-1}-1`$ squares, there are at least $`\frac m2`$ such letters $`3^i`$, and $`|B_0|\le\frac m4`$.

**Random sets.** Every set with $`s^3`$ elements in $`[3^{s-1},3^s)`$ for all large $`s`$, for example a random one, violates Corollary 3 ($`t=m^2`$), because it has more than $`cm^4`$ elements in $`[-N,N]`$. Such sets are already excluded by [T]. Corollary 1 is different: in my random samples only letters $`3^i`$ with $`i-m\le8`$ had five or more elements ($`m=10,20,30`$). This is an observation, not a proof.

**Trivial parameters.** For $`r=1`$ and $`|A|=1`$ the conclusion of Theorem 1 holds for every set, with $`K=2`$. For $`\Gamma=ℤ`$ and $`D<2`$ all admissible $`A`$ have at most $`\frac1{2-D}`$ elements, since $`|A+A|\ge2|A|-1`$. This is as it should be.

**The conditions in ternary letters are not sufficient.** Let $`S_i=\{\frac{i(i-1)}2,\dots,\frac{i(i+1)}2-1\}`$ (consecutive blocks of $`i`$ places), $`y_i=\sum_{k\in S_i}3^k`$ and $`\Lambda_2=\{y_i+y_j:1\le j<i\}`$. The $`y_i`$ are quasi-independent, and $`[\{y_1,\dots,y_n\}]_2`$ contains $`\frac12n(n-1)`$ elements of $`\Lambda_2`$. So $`\Lambda_2`$ violates special case (a) for $`r=2`$ and does not have (S). But it satisfies the conclusions of Corollaries 1 and 3 for every $`r`$. Indeed, if $`y_i+y_j`$, $`j<i`$, has at most $`r`$ digits at the places $`\ge m`$, then $`i\le r`$ (if all places of $`S_i`$ are $`\ge m`$) or $`\frac{i(i+1)}2\le m+r`$. These are at most $`m+r+r^2`$ elements. If $`m\ge r^2`$, all these digits are at the places $`m,\dots,m+r-1`$, so for $`\varepsilon m\ge r`$ one can take these places for $`I`$; for the finitely many smaller $`m`$ the number of elements is bounded. The note does not claim that its conditions are sufficient, so this is no objection.

## 2. Findings

### To be done before publication (all minor)

**F1. Summary, "a word of length at most $`r`$".** The empty word is not excluded there (Section 1 excludes it by $`1\le|n|`$). For the sentence on Corollary 2 this matters. With the empty word "such elements" would include $`\Lambda\cap(A-A)`$; for $`|A|=1`$, $`B=\emptyset`$, $`0\in\Lambda`$ the bound would say $`1\le0`$, and for $`|A|\ge2`$ it would be more than Corollary 2 says. Corrected text:

> where $`w`$ is a nonempty word of length at most $`r`$ over the letters $`b\in B`$ (a sum of at least one and at most $`r`$ different letters, each with a sign) and $`h\in A-A`$.

**F2. Sheet, definition of $`[B]_r`$.** "The sums of at least one and at most $`r`$ different letters $`\pm b`$, $`b\in B`$" can be read so that $`b`$ and $`-b`$ are two different letters. Then $`b+(-b)=0`$ and all of $`A-A`$ would be included. Corrected text (it agrees with the definition that is already on the sheet, in the paragraph on the first note):

> here $`[B]_r`$ is the set of all sums $`\sum_{b\in B}n_bb`$ with $`n_b\in\{-1,0,1\}`$, at least one and at most $`r`$ of them $`\ne0`$.

**F3. Section 1, sentence in parentheses after Corollary 3 (credit).** That a set with (S) is a Sidon set if its elements have altogether at most $`r`$ nonzero ternary digits is true. But the right reference is Theorem B of [N], because $`\{3^j\}`$ is quasi-independent; without signs this is a theorem of Bourgain. `NOTE-TRANSFERENCE-AND-FINITE-GROUPS.md` says itself ("Relation to earlier results") that its Corollary 2 is not new for $`\Gamma_0=\{0\}`$. Corrected text:

> (By Theorem B of [N] a set with (S) whose elements have altogether at most $`r`$ nonzero digits is a Sidon set, since $`\{3^j:j\ge0\}`$ is quasi-independent and the element $`0`$ does no harm. For words without signs this is due to Bourgain; see [N].)

In Section 6 one should add Theorem B to the item [N] and delete "and Corollary 2" in the item on the transference note. (The statement on ternary digits is even among the examples after Corollary B′ of [N].)

**F4. Remark 1, the example for the order of magnitude (credit).** The example and its proof are right. For $`r=1`$ the same fact is already stated in [D], Remark 5, with almost the same sets ($`R^i+3^s`$, Section 8 of `AUDIT-SETS-OF-SMALL-DOUBLING-2.md`), and [D], Remark 3 names the authors of examples of this kind. Text to be added after "already for Sidon sets":

> (for $`r=1`$ see [D], Remark 5; the following example is of a kind which goes back to Hewitt and Zuckerman and to Rudin, see [D], Remark 3)

**F5. Remark 2, "New here" (wording).** The comparison is right, but it is only a comparison with the other notes of this collection, and the text should say so. It also omits one point in favour of the note: for finite subgroups $`A`$ it is enough that $`B`$ is quasi-independent modulo $`A`$, while the transference note needs that all sums $`h+\sum n_bb`$ are pairwise different. Corrected text:

> Compared with the other notes of this collection the following is new for $`r\ge2`$: the case of intervals of integers and of other sets of small doubling; and for finite subgroups $`A`$ that $`K`$ does not depend on the exponent, and that $`B`$ need only be quasi-independent modulo $`A`$. (For $`r=1`$ see [D] and [L].)

If the author has searched the literature, he should add the result of this search. My own short search found nothing (Section 9).

**F6. Sheet, "For $`A=\{0\}`$ this is Bourgain's condition …" (credit, wording).** On the same sheet the condition with a uniform constant is called a formal consequence of Bourgain's theorem that was not found in the sources. So it should not be called his condition. And for $`r=1`$ only the second statement ("More precisely") is the condition of [D]; the first one uses [T] in addition. Corrected text, with the labels of the sheet:

> For $`A=\{0\}`$ this is the condition on words in (\ref{i:A}), without the translates $`\gamma+[B]_r`$, a uniform form of Bourgain's theorem. For $`r=1`$ the second statement is equivalent to the condition on quasi-independent sets $`X`$ in (\ref{i:doubling}).

"Quasi-independent modulo" is defined on the sheet in (\ref{i:layered}); the new text has to stand after it or refer to it.

### Optional

**O1. Say that the conclusions are real restrictions.** An earlier text on this problem had a condition that every set satisfies, so one sentence is useful. Proposed new remark:

> 4. *The conclusions are real restrictions.* The set $`\Lambda=\{3^i+3^j:0\le j<i\}`$ violates them for every $`r\ge1`$. Let $`A=\{0,\dots,\frac12(3^m-1)\}`$ and $`B=\{3^i:m\le i<4m\}`$. Each of the sets $`3^i+A-A`$, $`3^i\in B`$, contains the $`m`$ elements $`3^i+3^j`$, $`0\le j<m`$. So if $`B_0\subset B`$ and $`|B_0|\le\log|A|<1.1\,m`$, then $`B_0\ne B`$, and at least $`m\,|B\setminus B_0|`$ elements of $`\Lambda\cap([B]_r+A-A)`$ do not belong to $`[B_0]_r+A-A`$.

**O2. The case $`r\ge2`$ is really new.** Section 7 (C) below contains finite sets which satisfy the conclusions of [N], [D] and [T] with uniform constants, but not those of Theorem 1 and Corollary 2 for $`r\ge2`$. This could be added to Remark 2.

**O3. A shorter proof of $`q\le C\log|A|`$ in Corollary 2.** Section 7 (A) needs neither norming functionals nor Lemma 1 of [D] nor random coefficients.

**O4. The case $`r=1`$.** For $`r=1`$ Theorem 1 is not only a consequence but a reformulation of Theorem 1 of [D]. Apply [D] to $`X=B`$ and to $`X=-B`$ with $`2L`$ in place of $`L`$, and let $`B_0`$ be the set of all $`b`$ for which $`b+A-A`$ or $`-b+A-A`$ contains at least $`K`$ elements of $`\Lambda`$. Then $`|B_0|\le\frac1L\log|A|`$, and at most $`2K|B\setminus B_0|`$ elements remain. Special case (b) could say so.

**O5. Kahane's mesh condition.** For $`\Gamma=ℤ`$ and $`A=\{0,\dots,N\}`$ the set $`[B]_r+A-A`$ is a mesh with $`|B|+1`$ generators. For Sidon sets the classical condition ([D], Section 7) gives $`C(|B|+1)\log(1+r+N)`$ elements, a product in place of the sum in Corollary 2. It would be fair to name it in Section 6 as a related condition.

**O6. Heading.** The audited version does not yet have the heading of the published notes (who wrote and who audited the text, no human check).

## 3. Section 1 of the note

- **Definitions.** $`[B]_r`$ contains no empty word, and $`[\emptyset]_r=\emptyset`$. $`B=\emptyset`$ is quasi-independent modulo every $`V`$. If $`B`$ is quasi-independent modulo $`2A-2A`$, then $`[B]_r+A-A`$ and $`A-A`$ are disjoint, because $`w+h=h'`$ gives $`w\in2A-2A`$. So Theorem 1 makes no hidden statement on $`\Lambda\cap(A-A)`$. In Theorem 2 the sets $`[B]_r+F`$ and $`F`$ may meet; this does no harm, since the proof uses only $`\hat J(h_e)\ge\frac1D`$.
- **Several representations.** An element can have several representations $`w+h`$, since the difference of two words can have coefficients $`\pm2`$. The theorem counts only elements that have no representation over $`B_0`$. The proof fixes one representation for each element and removes at least all these elements. So the count is right.
- **Special case (a).** $`D=1`$, $`\log|A|=0`$, $`B_0=\emptyset`$. This is the first assertion of Theorem A of [N] with $`\rho=C=1`$, that is, for quasi-independent sets. The translates $`\gamma+[B]_r`$ are not contained in it, as the note says.
- **Special case (b).** For $`x\ne b`$ in $`B`$ the relations $`x\pm b\in2A-2A`$ are excluded. So the sets $`x+A-A`$ are pairwise disjoint and those with $`x\notin B_0`$ do not meet $`[B_0]_1+A-A=\pm B_0+A-A`$. The strict inequality gives $`B=B_0`$. With $`K+1`$ in place of $`K`$ this is Theorem 1 of [D] word by word, and for a finite subgroup $`A=W`$ ($`D=1`$, $`A-A=2A-2A=W`$) Corollary E1 of [L].
- **Corollary 1.** $`|A|=\frac12(3^m+1)`$, $`|A+A|=3^m\le2|A|`$, $`2A-2A=[-(3^m-1),3^m-1]`$. A nonzero multiple of $`3^m`$ is outside. $`L=(\log3)/\varepsilon\ge\log3>1`$, $`|I|\le\varepsilon m`$. The uniqueness argument is right, also for $`I=\emptyset`$.
- **Text after Corollary 3.** $`\lceil\sqrt t\,\rceil^2\le4t`$, so $`t+m^2\le5t`$. The other statements are right; see F3 for the reference.
- **Theorem 1 from Theorem 2.** $`\{\hat J\ne0\}=2A-2A`$, $`\hat J\ge\frac1D`$ on $`F=A-A`$, $`n_M(A-A)\le C(D)\log|A|`$ for $`|A|\ge2`$ by Lemma 1 of [D], and $`n_M(\{0\})=0`$. With $`C(D)L\ge1`$ in place of $`L`$ one gets $`|B_0|\le\frac1L\log|A|`$. $`K`$ depends only on $`\Lambda,r,L,D`$, because $`M=M(D)`$.
- **Subgroup $`\Gamma_1`$.** The Haar measure of the annihilator has $`\hat J=1`$ on $`\Gamma_1`$ and $`0`$ elsewhere. The sets $`x+F`$ lie in different cosets of $`\Gamma_1`$; as in (b) $`B_0=X`$. So $`n_2(F)\ge2L|X|>L|X|`$, where the factor $`2L`$ gives the strict inequality of Theorem E, with $`K+1`$ for "at least $`K`$".

## 4. Section 3 of the note (second reader)

- **Order of the constants.** $`\beta,M_1,L_1`$ depend on $`r,D,M,L`$ only, $`K_1`$ on these and $`\Lambda`$, and $`K\ge4\mathrm eK_1`$ is chosen last. $`\beta\le1`$, $`M_1\ge2`$, $`L_1\ge1`$. There is no circle.
- **Step 1.** Each removed letter removes fewer than $`K`$ elements, and every remaining element uses only remaining letters. $`ℰ_0=\emptyset`$ if $`B_0=\emptyset`$. The change of signs is injective on $`B_0`$, because $`b=\pm b'`$ is excluded.
- **Step 2.** $`(1-\frac1r)^{r-1}\ge\frac1{\mathrm e}`$; $`|A_x|\le k`$ and conditional mean at least $`k/\mathrm e`$ give probability at least $`\frac1{2\mathrm e}`$; the expectation gives (3.1); $`\frac k{2\mathrm e}\ge\frac K{4\mathrm e}\ge K_1`$.
- **Step 3.** The expansion of $`\hat T_w`$ is right. The mass is $`1`$, because $`\sum n_bb\in V`$ only for $`n=0`$. In $`a(\chi,x)`$ only $`n_x=1`$ and $`n_{x'}=0`$ for the other $`x'\in X`$ survive, while the $`n_y`$, $`y\in Y`$, are free. All terms are $`\ge0`$; here $`\hat J\ge0`$ is needed. The term $`n=n^e`$ gives $`2^{-|n^e|}\hat J(h_e)\ge\beta`$. This holds for letters of order two as well.
- **Step 4.** $`f=e-x`$ has at most $`r-1`$ letters, all in $`Y`$. In $`R_q`$ no monomial contains both $`u_y`$ and $`v_y`$. Lemma 1 (for fixed $`g`$) and then the definition of $`n_M(F)`$ (for the grid points) give (3.2), since $`\log4^{2|Y|}=4|Y|\log2<3|B_0|`$.
- **Step 5.** $`L_1|X|\ge(3+L)|B_0|`$, and Proposition 1 gives the strict inequality.

In [D] the number $`n_M`$ is used only in Step 3 of its Section 3, as the note says.

## 5. Section 4 of the note

- **Corollary 2, reduction.** At most $`K|B|+|E|`$ elements. For $`|A|=1`$ both $`B_0`$ and $`E`$ are empty. $`0\notin E`$, so Theorem 2 of [T] can be applied to $`E\subset\Lambda\setminus\{0\}`$, and $`q\ge1`$.
- **(4.1).** Now the words have up to $`r`$ letters, so the total degree is at most $`r`$ and $`M'=2^{r/2}M`$. No normalisation of signs is needed. The constant $`3`$ is right as in (3.2).
- **Upper bound.** (L6) of [D] is stated for coefficients of modulus at most $`1`$. With $`s^2=2\log(16|𝒱|)`$ the sum of the bounds is $`\frac14`$, and $`\|p\|_\infty\le q`$ covers the exceptional event.
- **Lower bound.** $`\int P\,dg=1`$ holds for every choice of the $`\varepsilon_\gamma`$, because $`Q`$ is quasi-independent; for $`2\gamma=0`$ the characters $`\gamma`$ and $`-\gamma`$ coincide, but they still have integral $`0`$. For fixed $`g`$ the $`\varepsilon_\gamma\gamma(g)`$ are independent and uniformly distributed, so $`𝔼\,\xi_\gamma(1+\xi_\gamma)=\frac12`$ and the other factors have mean $`1`$.
- **Conclusion.** $`\sqrt q\le4M's`$ gives $`q\le32M'^2\log(16|𝒱|)`$, and $`\log16\le4\log|A|`$. So $`q\le C_2\log|A|`$ and $`|E|\le C_1(\log|A|)^2`$.
- **Corollary 3.** $`[-N,N]`$ is a progression with $`3^m`$ terms, and Corollary 3 (b) of [T] also covers $`0`$. For $`m=t`$ the set $`B`$ is empty. The sum of both bounds is at most $`C'(t+m^2)`$, since $`m\ge1`$.

## 6. Sections 5 and 6 of the note and the sheet

- **Remark 1, Sidon sets.** Let $`S`$ be the Sidon constant. Each element has at most $`r`$ letters, so $`|ℰ_0|\ge K|B_0|/r`$. For $`n=|ℰ_0|`$ and a suitable choice of coefficients of modulus $`1`$ the argument of Step 4 and (L6) give $`n\le S\|p\|_\infty\le S\,2^{r/2}M(2\log(8|𝒱|))^{1/2}\sqrt n`$ with $`\log|𝒱|\le3|B_0|+n_M(F)`$. So $`n\le C(|B_0|+n_M(F))`$ with $`C=12\cdot2^rS^2M^2`$ if $`B_0\ne\emptyset`$. $`K\ge rC(1+L)`$ suffices. Neither $`J`$ nor quasi-independence is used.
- **Remark 1, example.** The exponents $`(i-1)k+j-1`$ are different and smaller than $`kl\le m`$. So the lower part has modulus less than $`3^m`$ and is a multiple of $`3^m`$; it is $`0`$, and all $`n_{ij}=0`$. Every translate $`3^{m+i}+A-A`$ contains exactly $`k`$ of the points. $`l=\lfloor m/k\rfloor\ge\frac m{2k}`$ and $`\log|A|\le m\log3`$ are right.
- **Remark 2.** Theorem 1 of the note on bounded exponent and Theorem 2 (b) of the transference note are quoted correctly. The latter is applied to $`\Gamma_0=W`$, $`B_i=\{0,b,-b\}`$; "pairwise different" is just the uniqueness that is needed there, and it excludes $`2b=0`$. See F5.
- **Remark 3** is right. For $`\log|A|\ge L`$ nothing is said on a single translate.
- **Section 6.** The credits to [D], [L], [N], [T] and Bourgain are right and fair, apart from F3 and F4. The removal of rare letters is as in Section 4.1 of [N], and [T] says that Bourgain used the estimate of $`q`$ by the arithmetical diameter.
- **Sheet.** All four sentences are true: the first is Corollary 2, the second Theorem 1 with $`K|B|`$ in place of $`K|B\setminus B_0|`$, and the example is Corollary 3 with $`m=\lceil\sqrt t\,\rceil`$, because $`j\ge\sqrt t`$ is the same as $`j\ge\lceil\sqrt t\,\rceil`$. See F2 and F6 for the wording.
- **Versions.** The copies of [D], [L], [N], [T] that I used are identical with the public ones (commit `981c8722`, 31 December 2026, 07:32 UTC). The quoted theorems of the other two notes have the same numbers and statements in the public versions.

## 7. Second derivations

They were found with knowledge of the note, so they are not independent reconstructions.

### (A) $`q\le C\log|A|`$ in the proof of Corollary 2

Let $`E,Q,q,B_0`$ be as in that proof, $`|A|\ge2`$, and $`e=\sum_bn^e_bb+h_e`$ for $`e\in Q`$. Consider the compact group $`G\times𝕋^{B_0}`$, its characters $`e'=(h_e,n^e)\in\Gamma\timesℤ^{B_0}`$, and the function
```math
k(g,w)=j(g)\prod_{b\in B_0}(1+\mathrm{Re}\,w_b),\qquad j=\frac1{|A+A|}\Bigl|\sum_{\gamma\in A+A}\gamma\Bigr|^2 .
```
Then $`k\ge0`$, $`\int k=1`$ and $`\sup k\le D|A|2^{|B_0|}`$. Moreover $`\int k\,\mathrm{Re}\,e'=2^{-|n^e|}\hat J(h_e)\ge\delta:=2^{-r}/D`$. The homomorphism $`(\gamma,l)\mapsto\gamma+\sum_bl_bb`$ maps $`e'`$ to $`e`$. So the $`e'`$, $`e\in Q`$, are quasi-independent, too. Let $`f=\sum_{e\in Q}\,\mathrm{Re}\,e'`$. Since $`\mathrm e^{\lambda u}\le\cosh\lambda+u\sinh\lambda`$ for $`|u|\le1`$, quasi-independence gives $`\int\mathrm e^{\lambda f}\le(\cosh\lambda)^q\le\mathrm e^{\lambda^2q/2}`$. By Jensen's inequality for the probability density $`k`$
```math
\mathrm e^{\lambda\delta q}\le\int\mathrm e^{\lambda f}k\le\sup k\cdot\mathrm e^{\lambda^2q/2}.
```
For $`\lambda=\delta`$ this is $`\frac12\delta^2q\le\log D+\log|A|+|B_0|\log2`$. As $`|B_0|\le\log|A|`$ and $`|A|\ge2`$, we get $`q\le C\log|A|`$ with $`C`$ depending only on $`r`$ and $`D`$. $`\square`$

### (B) The kernel of Step 3, the step that I find most critical

Let $`J_Y=\prod_{y\in Y}(1+\mathrm{Re}\,y)\,J`$. This is a probability measure, because $`Y`$ is quasi-independent modulo $`V`$. Choose $`g`$ with the law $`J_Y`$, and, given $`g`$, independent $`w_x\in𝕋`$, $`x\in X`$, with the densities $`1+\mathrm{Re}(\overline{w_x}x(g))`$. The mass of $`T_w`$ is $`1`$ for every $`w`$. So $`w`$ is uniformly distributed on $`𝕋^X`$, and $`T_w`$ is the conditional law of $`g`$ given $`w`$. The conditional mean of $`w_x`$ given $`g`$ is $`\frac12x(g)`$. Hence
```math
a(\chi,x)=𝔼\bigl(w_x\overline{\chi(g)}\bigr)=\tfrac12\hat J_Y(\chi-x),\qquad\hat J_Y(\chi')=\sum_{n\in\{-1,0,1\}^Y}2^{-|n|}\hat J\Bigl(\chi'-\sum_{y\in Y}n_yy\Bigr)\ge0 .
```
For $`e\in A_x`$ we have $`e-x=\sum_{y\in Y}n^e_yy+h_e`$ with $`|n^e|-1`$ letters. So $`a(e,x)\ge\frac12\,2^{-(|n^e|-1)}\hat J(h_e)\ge2^{-r}/D`$. $`\square`$

### (C) For $`r\ge2`$ the conclusions do not follow from those of [N], [D] and [T]

Let $`\varphi(t)\to\infty`$ be integers with $`\varphi(t)\le\frac{t-1}2`$, let $`e_0,\dots,e_t`$ be the unit vectors of $`ℤ^{t+1}`$, and $`N=\lfloor3^{\sqrt t}\rfloor`$. Choose a graph with the vertices $`1,\dots,t`$ and $`p=t\varphi(t)`$ edges, and let $`\Lambda_t`$ be the set of all $`e_i+e_j+h_{ij}e_0`$, where $`\{i,j\}`$ runs through the edges and $`h_{ij}\in\{-N,\dots,N\}`$.

1. *For $`D=2`$ and every $`r\ge2`$ the conclusions of Corollary 2 and Theorem 1 fail with constants that do not depend on $`t`$.* Let $`A=\{0,e_0,\dots,Ne_0\}`$ and $`B=\{e_1,\dots,e_t\}`$. All $`t\varphi(t)`$ elements of $`\Lambda_t`$ belong to $`[B]_2+A-A`$, while $`|B|+(\log|A|)^2\le4.3\,t`$. A set $`B_0\subset B`$ with $`|B_0|\le\log|A|`$ contains both ends of at most $`\frac12|B_0|^2\le1.7\,t`$ edges. As $`e_0,\dots,e_t`$ are linearly independent, at least $`t(\varphi(t)-1.7)`$ elements are not in $`[B_0]_r+A-A`$.
2. *[D]: if $`|A+A|\le D|A|`$, then every translate $`x+A-A`$ contains at most $`2(2D-1)^2`$ elements of $`\Lambda_t`$.* Let $`k`$ be the affine dimension of $`A`$. Freiman's lemma $`|A+A|\ge(k+1)|A|-\frac12k(k+1)`$ and $`|A|\ge k+1`$ give $`D\ge\frac k2+1`$. So $`x+A-A`$ lies in a linear space of dimension at most $`k+1\le2D-1`$. A graph with $`s`$ edges has a star or a matching with at least $`\sqrt{s/2}`$ edges, and the corresponding elements of $`\Lambda_t`$ are linearly independent. So $`\sqrt{s/2}\le2D-1`$.
3. *[T]: $`|E|\le2q(E)^2`$ for all $`E\subset\Lambda_t`$.* This is the same argument, because linearly independent sets are quasi-independent.
4. *[N]: for a suitable choice of the $`h_{ij}`$ there is for every $`r`$ a number $`K_r`$, not depending on $`t`$, with $`|\Lambda_t\cap(\gamma+[B]_r)|\le K_r|B|`$ for all $`\gamma\inℤ^{t+1}`$ and all finite nonempty sets or families $`B`$ in $`ℤ^{t+1}`$, quasi-independent or not.* Choose the $`h_{ij}`$ independently and uniformly. Let $`|B|=n`$, let $`E\subset\Lambda_t\cap(\gamma+[B]_r)`$ have $`u\ge4n`$ elements, and fix one word for each of them. Then the vector of the $`u`$ numbers $`h_{ij}`$ of $`E`$ lies in the linear space which is spanned by $`(1,\dots,1)`$ and by the columns of a matrix with $`u`$ rows and $`n`$ columns, whose rows are in $`\{-1,0,1\}^n`$ and have at most $`r`$ nonzero entries. There are at most $`(2n+1)^{ru}`$ such matrices. A linear space of dimension at most $`n+1`$ contains at most $`(2N+1)^{n+1}`$ points of $`\{-N,\dots,N\}^u`$, and $`n+1\le2n\le\frac u2`$. So the probability that such $`B,\gamma,E`$ exist is at most
```math
\sum_{u=4}^{p}\ \sum_{1\le n\le u/4}p^u(2n+1)^{ru}(2N+1)^{-u/2}\le\sum_{u\ge4}\frac u4z^u,\qquad z=t^{2r+2}\,3^{-\sqrt t/2},
```
because $`p`$, $`2n+1\le t^2`$ and $`2N+1\ge3^{\sqrt t}`$. This is smaller than $`1`$ if $`z\le\frac14`$, and this holds for all $`r\le r(t)`$ with some $`r(t)\to\infty`$. For these $`r`$ we get $`|\Lambda_t\cap(\gamma+[B]_r)|<4|B|`$, with one choice of the $`h_{ij}`$ for each $`t`$. For fixed $`r`$ only finitely many $`t`$ remain, and for these $`|\Lambda_t|\le t^2`$.

The union of the $`\Lambda_t`$ in independent summands $`ℤ^{t+1}`$ of one group satisfies 2 and 3 with the same constants. By Theorem 1 it does not have (S), although [D] and [T] do not show this. (I have proved 4 only for the single sets $`\Lambda_t`$, not for the union.) So the case $`r\ge2`$ has a content of its own. $`\square`$

## 8. Attempts to break the statements, and tests

None of these attempts succeeded: $`B=\emptyset`$; $`|A|=1`$; $`0\in\Lambda`$; elements of $`\Lambda`$ in $`A-A`$; elements with several representations; letters of order two; $`r=1`$ (then $`Y=\emptyset`$) and $`r>|B|`$; $`n_M(F)=0`$; $`B_0=\emptyset`$ and $`B_0=B`$; $`[B]_r+F`$ meeting $`F`$; $`m=t`$ and $`t=1`$ in Corollary 3.

The programs are in the folder `checks/bounded-words-1/`; their outputs are not published. They are checks for small parameters and not proofs. No test contradicts the note.

- `test_ternary.py` (exact integers): the facts in the proof of Corollary 1 for $`m\le6`$ ($`2A-2A`$ for $`m\le4`$); the rounding in Corollary 3 for $`t\le200000`$; the example of Remark 1 for all 127 triples with $`kl\le m\le10`$. For $`\Lambda_1`$ the quotient of the number of elements and $`t+m^2`$ in Corollary 3 ($`r=1`$, $`t=m^2`$) is 2.2, 4.7, 9.7 for $`m=5,10,20`$. In Corollary 1 ($`r=1`$, $`t=4m`$, $`\varepsilon=1`$, the best set $`I`$) the number of remaining elements divided by $`t-m`$ is 3.3, 6.7, 13.3, 26.7 for $`m=5,10,20,40`$. For the squares with $`m\le i<\frac32m`$ and $`\varepsilon=\frac14`$ it is 5.2, 95.8, 1869 for $`m=8,16,24`$. For random sets with $`s^3`$ elements in $`[3^{s-1},3^s)`$ the number of elements in $`[-N,N]`$ divided by $`2m^2`$ is 11, 48, 109 for $`m=10,20,30`$. The test for $`\Lambda_2`$ corrected a first version of my bound.
- `test_kernel.py`: Step 3 with exact fractions in four finite groups (2692 pairs, 31 letters of order two); Steps 1 and 2 for 200 random systems of words, for at most nine letters with the exact expectation; Lemma 1 on random samples; $`\int P=1`$, the exponential moments and the final inequality of (A).
- `test_example_r2.py`: the elementary facts used in (C).

## 9. Literature, and what I did not check

I read the quoted statements in [D], [L], [N], [T], in the two notes that are mentioned for comparison, and J.-P. Kahane, *Mailles et ensembles de Sidon*, arXiv:0709.4383v1 (2007), (1.3), for O5. Two web searches for later results on sets with $`A(\Lambda)=B_0(\Lambda)`$ and for conditions of the form of Corollary 2 found nothing that contains Theorem 1 or Corollary 2. This was not a systematic search. Freiman's lemma in Section 7 (C) is used as well known.

I took Theorem 2 of [D], Theorem 2 and Corollary 3 (b) of [T], the theorems of [L] and [N] and Lemma 1 of [D] as given. I give no verdict on Section 2. There is no independent (blind) reconstruction in this report, and no human has checked it.
