*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-WHERE-THE-METHOD-STOPS-FOR-Z.md`, the complete text. The verdict is VALID WITH MINOR FIXES: no mathematical error and no gap. All findings, F1 to F11, are carried out in the published version, some of them in slightly other words; the numbers of the lines refer to the audited version. The report says that nobody else has checked the proofs in F6 and F7. After it was written, the coordinating AI agent checked F6 (a), (b) and F7 (a), and the AI agent that prepared the publication checked F6 (c), (d) and F7 (b). Section 4 contains second derivations of three steps, written with knowledge of the text. The programs and their outputs are in `checks/method-stops/`. sha256 of the original report: 6b6160684fb0aa764f6b4c490312d005a4a75bc854afaed41639a4820d6447df.*

# Audit of the note "Where the method of random Gibbs measures stops in groups of unbounded exponent"

31 December 2026. Written by an AI agent that had no part in writing the note. No human has checked this report.

**Object.** The audited version of `NOTE-WHERE-THE-METHOD-STOPS-FOR-Z.md`, 45134 bytes, sha256 `6a53ba3d3659477644a4617f867ad6002585475631466f2648ddf3a030f2f41e` ("the note"), all sections. Line numbers are those of this version, and the notation is that of the note. [SF] is `NOTE-SUMSETS-AND-THE-FIRST-PART.md` (47667 bytes, sha256 `8f7defb98d6fb57968c4835ac29be70098e93145c878d01f9e85fc92bfa6db3b`). I read the statements of [SF] and of `NOTE-LIFTED-RANDOM-SETS.md` (3809 bytes, sha256 `41bec1d17f6e58fa67123ad050d8f9c97f5087bd47f3ae64f1d95cf18ea2e668`) once; their proofs were not my part. I formed my opinion before I saw any other report on the note, and I have not seen one.

## 1. Result

**I found no mathematical error and no gap.** Every lemma, proposition and example is right as stated, with all constants. The findings concern sentences on what is not known, missing references, and one sentence that needs a form "in the mean" of Proposition 5.

**Verdict for the note as a whole: VALID WITH MINOR FIXES.**

| Item | Verdict | Finding |
|---|---|---|
| Section 0, (0.1), (0.2), what is used from [BE] | VALID | |
| Proposition 1 | VALID | |
| Remark 1 | VALID WITH MINOR FIXES | F6 (last sentence) |
| Proposition 2, Remark 2 | VALID | |
| Lemma 1 | VALID | |
| Proposition 3, Remark 3 | VALID | |
| Proposition 4 | VALID | |
| Paragraph after Proposition 4, Remark 4 | VALID WITH MINOR FIXES | F1, F7 |
| Proposition 5, with the remark on eigenvalues | VALID | |
| Sentence after Proposition 5 ("the open case") | VALID WITH MINOR FIXES | F8 |
| (2.3), Example 1 | VALID | last sentence: F6 |
| Example 2 | VALID | |
| Question 1, statements (1) to (5) | VALID | additions: F2, F10 |
| Example 3 | VALID | |
| Statement (I): its proof in exponent $`N`$ | VALID | |
| Section 3, (a), (b), (c), (d) | VALID | |
| (I) and (II) together give a positive answer in all groups | VALID | |
| "Layers would give (II)" | VALID | |
| Test case; Sections 4 and 5 (what is settled, credits) | VALID WITH MINOR FIXES | F3, F4, F9 |

The findings with mathematical content are these three.

* **F6.** The note says twice that it is not known whether the maximisers $`\nu^M`$ can have very many active characters. For a single $`M`$ they can, and the example is simple. Only the mean over the process $`M(t)`$ is open.
* **F7.** The hypotheses (2.1) and (2.2) "for all $`M`$", with a constant that does not depend on $`A`$, are false in general, already in groups of exponent 2. Propositions 4 and 5 are conditional, so this is no error; but only the forms in the mean can be expected to hold in general.
* **F8.** The sentence on "the open case" after Proposition 5 needs Proposition 5 under a hypothesis in the mean. This form is true with the same proof, but it is not stated.

The proofs in F6 and F7 are new in this report; nobody else has checked them.

## 2. Findings

### F6 (lines 37 and 118). Single maximisers can have exponentially many active characters

*Place.* Remark 1, last sentence: "I have no example of this kind for the measures $`\nu^M`$ themselves." Example 1, last sentence: "whether these can have so many active characters is not known to me."

*How serious.* Minor. Nothing in the note depends on it, but the question has a simple answer for single $`M`$.

*(a) Principle.* Let $`G`$ be finite and $`A=\Gamma\setminus\{0\}`$. **Every $`\nu=g\,dx\in P_\delta`$ with $`g>0`$ is $`\nu^M`$ for some $`M\inℂ^A`$.** Take $`M_a=\int\bar a\log g\,dx`$. Then $`p_M=\log g-\int\log g\,dx`$ is real, so $`H_M=p_M`$ and $`\nu_M=\nu`$. The measure $`\nu_M`$ is the only maximiser of $`\int H_M\,d\nu'-D(\nu'\|dx)`$ among all probability measures $`\nu'`$. As it belongs to $`P_\delta`$, $`\nu^M=\nu_M=\nu`$.

*(b) Simplest example.* Let $`\nu=(1-\delta)dx+\delta\cdot(\text{unit mass at }0)`$. All coefficients at $`\chi\ne0`$ are equal to $`\delta`$. So all $`|G|-1`$ characters $`\chi\ne0`$ are active, and $`D(\nu\|dx)\le\delta\log|G|`$.

*(c) An example like Example 1.* In (b) the group generated by the active characters has only $`|G|`$ elements, and this is harmless if the exponent is bounded. In the following example the active characters are many, the entropy is small, and the group which they generate is as large as we want. Let $`G=(ℤ/m)^n`$, $`m\ge3`$, $`\theta_j\in\frac{2\pi}mℤ\cap(-\pi,\pi]`$ the coordinates, $`T=\{\chi_k:k\in\{-1,0,1\}^n\setminus\{0\}\}`$, $`r_0^2=\frac{1-\delta}{\delta n3^n}`$, $`\nu_1`$ the uniform distribution on $`B_0=\{|\theta_j|\le r_0\text{ for all }j\}`$ (so $`B_0=-B_0`$, and $`\hat\nu_1`$ is real), and
```math
\nu=(1-\delta)dx+\delta\nu_1+\sum_{\chi\in T}\epsilon_\chi\,\chi\,dx,\qquad\epsilon_\chi=\delta\,(1-\hat\nu_1(\chi)).
```
We have $`0\le1-\hat\nu_1(\chi_k)\le\frac12\int\langle k,\theta\rangle^2d\nu_1\le\frac12nr_0^2`$ (for $`r_0\ge\pi`$ the last number is larger than $`2`$, and the bound is trivial). So $`s:=\sum_{\chi\in T}\epsilon_\chi\le\frac12(1-\delta)`$, and the density of $`\nu`$ is at least $`\frac12(1-\delta)>0`$. Further $`\hat\nu=\delta`$ on $`T`$, and $`|\hat\nu|=\delta|\hat\nu_1|\le\delta`$ at the other $`\chi\ne0`$. Hence $`\nu\in P_\delta`$, and by (a) $`\nu=\nu^M`$ for $`A=\Gamma\setminus\{0\}`$ and some $`M`$. All $`3^n-1`$ elements of $`T`$ are active; they generate $`\Gamma`$, which has $`m^n`$ elements. The measure $`\nu`$ is the sum of $`(1-\delta-s)dx`$, $`\delta\nu_1`$ and a positive measure of mass $`s`$ whose density is at most $`2s`$. If $`r_0<\pi`$, $`\theta_j`$ takes $`1+2\lfloor r_0m/2\pi\rfloor\ge r_0m/2\pi`$ values in $`B_0`$, so $`|B_0|\ge(r_0/2\pi)^n`$. By convexity
```math
D(\nu\|dx)\le\log2+\delta\log\frac1{|B_0|}\le\log2+\delta n\log^+\frac{2\pi}{r_0}\le C(\delta)\,n^2\qquad\text{for every }m\ge3 .
```
So for single maximisers neither $`|\mathrm{Act}(M)|`$ nor $`\log|\langle\mathrm{Act}(M)\rangle|`$ is bounded by $`C(\delta)(1+D(\nu^M\|dx))`$.

*(d) The same with $`A=T`$ and $`M=\lambda(1,\dots,1)`$, $`\lambda`$ large.* For this $`M`$ the function $`H_M`$ is even, so $`\nu^M`$ is even. The even measures in $`P_\delta`$ form a polytope $`𝒫`$ with vertices $`v_i`$. Let $`\Delta(\nu)=\sum_{\chi\in T}(\delta-\hat\nu(\chi))`$; this is linear and $`\ge0`$ on $`𝒫`$. The face $`\{\Delta=0\}`$ contains the measure of (c). Let $`\nu_0`$ minimise $`D(\cdot\|dx)`$ on this face; it has a positive density, so the derivative $`L`$ of $`D(\cdot\|dx)`$ at $`\nu_0`$ is finite, and $`L(v_i-\nu_0)\ge0`$ for the $`v_i`$ in the face. With $`\Delta(v_i)\ge\Delta_0>0`$ and $`L(v_i-\nu_0)\ge-C`$ for the other $`v_i`$ we get $`D(\nu\|dx)\ge D(\nu_0\|dx)-\frac C{\Delta_0}\Delta(\nu)`$ on $`𝒫`$. Since $`\int H_M\,d\nu=\lambda(\delta|T|-\Delta(\nu))`$, $`\nu_0`$ is the maximiser for $`\lambda\ge C/\Delta_0`$, and all of $`T`$ is active.

*Corrected text.* In Remark 1, instead of the last sentence:

> Single maximisers $`\nu^M`$ do not satisfy such a bound either. If $`A=\Gamma\setminus\{0\}`$, every $`\nu\in P_\delta`$ with a positive density $`g`$ is equal to $`\nu^M`$ if $`M`$ consists of the Fourier coefficients of $`\log g`$. For example, for $`\nu=(1-\delta)dx+\delta\cdot(\text{unit mass at }0)`$ all $`\chi\ne0`$ are active, and $`D(\nu\|dx)\le\delta\log|G|`$. So (1.1) can only come from the mean over the process $`M(t)`$. For these means I have no example.

In Example 1, instead of the last sentence:

> This is an example for the inequality. A similar measure on $`(ℤ/m)^n`$, $`m\ge3`$, is a maximiser $`\nu^M`$ for $`A=\Gamma\setminus\{0\}`$ and one $`M`$ [here the example (c)]. Whether the maximisers $`\nu^{M(t)}`$ can have so many active characters in the mean is not known to me.

### F7 (line 91; hypotheses of Propositions 4 and 5). (2.1) and (2.2) for all $`M`$ are false in general

*What.* The note says "I know no bound for the coefficients in (2.1)". One can say more: a bound for all $`M`$ by a constant that does not depend on $`A`$ does not exist, already in $`(ℤ/2)^{n+1}`$ and for simple sets $`A`$. *How serious.* Minor: both propositions are conditional, and Remark 4 already has the right form of the hypothesis.

*(a) Example for (2.1).* Let $`\delta\in(0,1)`$, $`\rho=n^{-1/2}<\min(\delta,\sqrt\delta-\delta)`$, let $`\varepsilon_0,\dots,\varepsilon_n`$ be the coordinates of $`\{-1,1\}^{n+1}`$, and let $`\nu`$ be the law for which $`\varepsilon_0`$ is uniform and, given $`\varepsilon_0`$, the $`\varepsilon_j`$ are independent with mean $`\delta+\rho\varepsilon_0`$. For $`S\subset\{1,\dots,n\}`$, $`|S|=s`$, and $`\varepsilon_S=\prod_{j\in S}\varepsilon_j`$
```math
\int\varepsilon_S\,d\nu=\tfrac12\bigl[(\delta+\rho)^s+(\delta-\rho)^s\bigr],\qquad\int\varepsilon_0\varepsilon_S\,d\nu=\tfrac12\bigl[(\delta+\rho)^s-(\delta-\rho)^s\bigr].
```
For $`s=0`$ the second number is $`0`$, for $`s=1`$ the numbers are $`\delta`$ and $`\rho<\delta`$, and for $`s\ge2`$ both are smaller than $`(\delta+\rho)^2<\delta`$. So $`\nu\in P_\delta`$ and $`\mathrm{Act}=\{\varepsilon_1,\dots,\varepsilon_n\}`$. The logarithm of the density is $`\sum_j\log(1+\varepsilon_j(\delta+\rho\varepsilon_0))`$, a combination of $`1`$ and the elements of $`A_0=\{\varepsilon_0,\varepsilon_j,\varepsilon_0\varepsilon_j:1\le j\le n\}`$. Hence $`\nu=\nu_M=\nu^M`$ for some $`M\inℂ^{A_0}`$, and the same is true for every $`A\supset A_0`$. By symmetry $`\Pi_M\varepsilon_0=c\sum_j(\varepsilon_j-\delta)`$, and since the density is positive, this representation is unique. With $`S_n=\sum\varepsilon_j`$ we have $`\mathrm{Cov}(\varepsilon_0,S_n)=n\rho`$ and $`\mathrm{Var}(S_n)=n(1-\delta^2-\rho^2)+n^2\rho^2\le2n`$, so $`c\ge\rho/2`$ and
```math
\sum_\chi|c_\chi|=nc\ge\tfrac12\sqrt n .
```
The hypothesis of Proposition 4 on $`F`$ can hold for the same sets. For $`A=\Gamma\setminus\{0\}`$ one can take $`d=2(\log|G|+1)`$, and $`F(3\kappa^2)\le\log(1+e^{3\kappa^2d}/|G|)\to0`$ for $`n\to\infty`$ if $`\kappa^2<\frac16`$. So in this case Proposition 4 cannot be applied with a fixed $`C_1`$, although its conclusion is true (the exponent is 2; see the statement after (I) in the note).

*(b) Example for (2.2).* Let $`\delta=\frac14`$, $`n=4k`$ with $`k`$ odd. Let $`a\in\{-1,1\}`$ be uniform, and given $`a`$ let $`\varepsilon=(\varepsilon_1,\dots,\varepsilon_n)`$ be uniform on $`\{\sum\varepsilon_j=k+a\}`$ or on $`\{\sum\varepsilon_j=k+3a\}`$, each with probability $`\frac12`$. Let $`\kappa_s(\sigma)`$ be the mean of $`\varepsilon_1\cdots\varepsilon_s`$ on $`\{\sum\varepsilon_j=\sigma\}`$. The coefficient at $`\varepsilon_S`$, $`|S|=s`$, is $`\frac14\sum_\sigma\kappa_s(\sigma)`$, and at $`a\varepsilon_S`$ it is $`\frac14\sum_\sigma\pm\kappa_s(\sigma)`$ with the sign of $`\sigma-k`$, where $`\sigma\in\{k-3,k-1,k+1,k+3\}`$. *Claim: for large $`n`$ the coefficient at each $`\varepsilon_j`$ is exactly $`\frac14`$, and all others at characters $`\ne1`$ are at most $`\frac1{16}+\frac Cn`$ in modulus.*
 * $`s=0`$: the coefficient at $`a`$ is $`0`$. $`s=1`$: $`\frac kn=\frac14`$ and $`\frac2n`$.
 * Multiplication by $`\sum\varepsilon_j`$ gives $`(n-s)\kappa_{s+1}=\sigma\kappa_s-s\kappa_{s-1}`$. So $`|\kappa_{s+1}|\le\max(|\kappa_s|,|\kappa_{s-1}|)`$ if $`\sigma+2s\le n`$. As $`|\kappa_2|,|\kappa_3|\le\frac1{16}+\frac Cn`$, this bound holds for $`2\le s\le\frac{n-\sigma}2+1`$.
 * $`\varepsilon_1\cdots\varepsilon_n=(-1)^{(n-\sigma)/2}`$ is constant on the slice. So $`|\kappa_{n-s}|=|\kappa_s|`$, and the bound holds also for $`\frac{n+\sigma}2-1\le s\le n-2`$.
 * For $`s`$ between these ranges $`\binom ns\kappa_s`$ is the coefficient of $`z^s`$ in $`(1+z)^{(n+\sigma)/2}(1-z)^{(n-\sigma)/2}`$. The maximum of this polynomial on $`|z|=1`$ is $`2^ne^{-nh/2}`$, where $`h`$ is the entropy (natural logarithm) of the distribution $`\frac12(1\pm\frac\sigma n)`$, and $`\binom ns\ge e^{nh}/(n+1)`$. So $`|\kappa_s|\le(n+1)e^{n(\log2-\frac32h)}`$, which is exponentially small because $`h\to0.6615`$ and $`\frac32\cdot0.6615>\log2`$.
 * $`s=n-1`$ and $`s=n`$: $`\kappa_{n-1}=\pm\frac\sigma n`$ and $`\kappa_n=\pm1`$ with signs that alternate in $`\sigma`$; the coefficients are $`\pm\frac1n`$, $`0`$ and $`0`$, $`0`$.

 Mix this measure with a small multiple of $`\prod_j(1+\frac14\varepsilon_j)\,dx`$. The density becomes positive, the coefficients at the $`\varepsilon_j`$ stay $`\frac14`$, the others stay smaller. By F6 (a) the mixture is $`\nu^M`$ for $`A=\Gamma\setminus\{0\}`$ and some $`M`$, with $`\mathrm{Act}(M)=\{\varepsilon_1,\dots,\varepsilon_n\}`$. Before the mixing, $`\mathrm{Var}(\sum\varepsilon_j)=5`$ and $`\mathrm{Cov}(a,\sum\varepsilon_j)=2`$, so the projection of $`a`$ is $`\frac25\sum(\varepsilon_j-\frac14)`$, with $`\sum|c_\chi|^2=0.16\,n`$; after the mixing it is at least $`0.15\,n`$. (In exact arithmetic the coefficients are smaller than $`\frac14`$ for all tested $`n\ge12`$.)

*Corrected text*, to be added at the end of the paragraph of line 91:

> A bound (2.1) for all $`M`$ by a constant that depends only on $`\kappa`$ and $`\delta`$ is false in general, already in $`(ℤ/2)^{n+1}`$. Let $`\varepsilon_0,\dots,\varepsilon_n`$ be the coordinates and let $`A`$ contain all $`\varepsilon_0,\varepsilon_j,\varepsilon_0\varepsilon_j`$ $`(1\le j\le n)`$. The law for which $`\varepsilon_0`$ is uniform and, given $`\varepsilon_0`$, the $`\varepsilon_j`$ are independent with mean $`\delta+n^{-1/2}\varepsilon_0`$ is $`\nu^M`$ for some $`M\inℂ^A`$ if $`n>n_0(\delta)`$; its active characters are $`\varepsilon_1,\dots,\varepsilon_n`$, and $`\Pi_M\varepsilon_0=c\sum_j(\varepsilon_j-\delta)`$ with $`nc\ge\frac12n^{1/2}`$. So one can only hope for a bound in the mean, as in Remark 4.

### F8 (line 109; Remark 4, line 93). "The open case" after Proposition 5

*What is wrong.* The sentence "So in the first part the open case is the one in which there are, **on the way**, many more than $`d`$ active characters, or active characters for which the functions … are nearly linearly dependent" needs (2.2) only on the way, that is for $`M=M(t)`$ in the mean. But Proposition 5 assumes (2.2) for all $`M`$ and all $`a`$, and Remark 4 speaks only of (2.1). By F7 (b) the difference is real. *How serious.* Minor; the missing statement is true and has the same proof.

*Corrected text*, to be added to Remark 4 or after the proof of Proposition 5:

> In the same way it is enough in Proposition 5 that there is a Borel function $`C_1(M)`$ which bounds, for each $`M`$, the mean of $`(\sum_\chi|c_\chi|^2)^{1/2}`$ over the $`2|A|`$ functions $`\Pi_M\mathrm{Re}\,a`$, $`\Pi_M\mathrm{Im}\,a`$, and that $`𝔼\,C_1(M(t))\le C_1`$ for $`0\le t<1`$.

*Proof.* The hypothesis is used only for $`\|h-𝔼(h|Y)\|\le\eta(\sum|c_\chi|^2)^{1/2}`$. Summation over $`a`$ gives $`4C_1(M)\eta`$ in place of $`4C_1\eta`$ in the bound for $`\omega(M)`$, and $`\eta=z(t)`$ does not depend on $`M`$; take expectations.

### F1 (lines 91, 147 to 149, Section 5). The second way through the first part is not mentioned

*What.* "**So the first part stops at one point: I know no bound for the coefficients in (2.1).**" This describes the way of Propositions 4 and 5. The note [SF], written at the same time, has a way that needs no bound for coefficients, and the note does not refer to it. [SF], Theorem B: if $`A`$ is a finite subset of a torsion-free group such that $`\langle A\rangle`$ has the property (F) of [SF] with a constant $`C_F`$, then $`F(3\kappa^2)\le\beta_0(\kappa,\delta,C_F)\,d`$ implies $`N_\delta(A)\ge\kappa/4`$; by [SF], Proposition C, (F) would follow from a positive answer to Question Q there. [SF], Theorem A: in all groups the first part holds if complex measures of norm at most $`1`$ are allowed in place of probability measures. (According to Section 5 of [SF], the idea to use Følner sets instead of bounds for coefficients comes from the author of the note.) *How serious.* Presentation, but it should be changed, since the reader of (I) wants to know what is known on (I).

*Corrected text.* In line 91: "**So on this way the first part stops at one point: …**". After (I):

> There is a second way which needs no bound for coefficients. In torsion-free groups with the property (F) of [SF] (existence of Følner sets $`S`$ for every finite set $`T`$ of characters with $`\log|S|\le C_F\log(2/c)\,q(T)`$) statement (I) holds with $`C_0=3`$, $`c_0=\frac14`$, $`K_0=1`$ and a number $`\beta`$ which depends also on $`C_F`$ ([SF], Theorem B). Whether the groups $`ℤ^n`$ have (F) with a common constant is open; it would follow from a positive answer to Question Q of [SF]. If complex measures of norm at most $`1`$ take the place of the probability measures, the first part holds in all groups ([SF], Theorem A).

In Section 5 an entry for [SF] is needed.

### F2 (line 133). "What is known to me" on Question 1

*What.* [SF], Proposition E (c), answers Question 1 positively for a class of sets; it is not in the list. *How serious.* Reference. *Corrected text:*

> (6) Let $`\Gamma`$ be torsion-free, let $`T`$ generate a group of rank $`r\ge1`$, and let $`\Delta(T)`$ be the largest index in $`\langle T\rangle`$ of a subgroup generated by $`r`$ linearly independent elements of $`T`$. Then the left side is at least $`(\frac\eta{\mathrm e\pi})^r\Delta(T)^{-2}`$. If $`q(T)=r`$, then $`\Delta(T)=1`$; so for these sets the answer is yes, with $`H_\infty(\eta)=\log\frac{\mathrm e\pi}\eta`$ ([SF], Proposition E). An example is $`T=\{e_i-e_j:i<j\}`$.

### F3 (line 180). The test case is already named in [TR]

*What.* The class of the test case is contained in the class named in [TR], Section 4 ("A simple class to which Theorem 2 does not apply in general consists of the sets $`\Lambda\subset\prod'_i\{0,1\}\subsetℤ^{(ℕ)}`$ whose elements have an unbounded number of nonzero coordinates"), where also its images $`\{\sum_{i\in J}Q_i\}`$ in $`ℤ`$ are discussed. For the question itself the two classes are equivalent: by [TR], Fact 3 (a), (b), (d), a set with (S) that is not a Sidon set gives finite subsets whose union in a direct sum is again such a set. *How serious.* Credit. *Corrected text:* "*A test case* (it is named already in [TR], Section 4) which, as far as I know, is not covered by any of the present results: …"

### Trivial and optional points

* **F4 (lines 194, 195).** [TR] and [QR] are dated "31 December 2026". Both files say "Written on 30 December 2026"; they were put into the collection on 31 December.
* **F5 (line 171), optional.** "that Steinhaus variables are used there makes no difference, by truncation of the $`|g_a|`$; or use [QR], Theorem 2, …": Theorem 2 of [QR] is stated with Steinhaus variables, too. The remark on truncation should cover both references.
* **F9, optional.** (i) Line 184: the implication "Layers would give (II)" is proved in the note (with [LS]), but it is not in the list "Proved here". (ii) Line 135, the remark in parentheses before Example 3: say that the arc with midpoint $`1`$ has length at least $`\frac\eta{10}`$. With $`\frac\eta{20}`$ in place of $`\frac\eta{10}`$ the proof gives a point $`z`$ with $`|\arg\psi_j(z)|\le\frac\eta{20}`$ for the preceding characters and $`|\chi_\epsilon(z)-1|=2\sin\frac{5\eta}4\ge1.89\,\eta>\eta`$.
* **F10 (line 133, (3)), optional.** The bound with the additional factor $`\log q(T)`$ is known in this form: T. Sanders, *On certain other sets of integers*, arXiv:1007.5444, version 2 of 31 January 2011, Corollary 6.4, gives for a set of characters whose largest dissociated subsets (in a slightly weaker sense) have $`k`$ elements a Bohr set of measure at least $`(2k)^{-O(k)}`$ on which $`|1-\gamma|\le\frac12`$ for all $`\gamma`$ in the set. It could be cited.
* **F11 (line 171), optional.** "(II) was tested only on a few examples": no example is given. Say which, or leave the sentence out.

## 3. Derivations

All steps were done again by hand, in several passes. I give the points at which something could go wrong.

### 3.1 Section 0

* By Jensen's inequality $`𝔼\|\sum g_aa\|_\infty\ge𝔼(\sum|g_a|^2)^{1/2}\ge(\sum(𝔼|g_a|)^2)^{1/2}=(|A|\pi/2)^{1/2}`$. So (0.1) implies $`d\ge\pi/2`$, and the condition $`d\ge1`$ is no restriction.
* For $`d=\log|\langle A\rangle|`$ one takes the maximum over $`|\langle A\rangle|\ge2`$ points; this gives (0.1) with a factor of at most $`(2+2/\log2)^{1/2}\le2.22`$. The factor $`4`$ is right.
* (0.2) follows from $`𝔼\,\mathrm{Re}(\zeta z)\mathrm{Re}(\zeta z')=\mathrm{Re}(z\bar z')`$ for a standard $`\zeta`$.
* I read Sections 2.1, 2.2 and 2.5 of [BE] again with this question in mind: $`d`$ enters only through $`K`$ and $`X(0)=d`$; the exponent enters only through $`\log|\langle\mathrm{Act}(M)\rangle|\le q\log N`$.

### 3.2 Proposition 1

(i) $`f=H_\xi-\Pi_MH_\xi`$ is bounded by $`C_M|\xi|_1`$, because $`ℰ_M`$ has finite dimension. For small $`\xi`$ the measure $`(1+f)\nu^M`$ is in $`P_\delta`$: the coefficients at the active characters do not change, and the others are finitely many and smaller than $`\delta`$. The dependence of $`C_M`$ on $`M`$ is harmless. In the proof of Lemma 2.2 of [BE] the expansion is used for fixed $`M`$, and the limit is taken with Fatou's lemma, which is allowed because $`V(M+\xi)\ge V(M)+\int H_\xi\,d\nu^M`$. With $`\|\mathrm{Re}\,a\|^2+\|\mathrm{Im}\,a\|^2=1`$ and $`|A|/K=d`$ we get $`𝔼_\xi\|f\|^2=\kappa^2hd(1-\omega(M))`$, hence $`D^+y\le\frac{\kappa^2}2𝔼\,\omega`$. For $`\Phi`$ only measurability is needed.

(ii) $`𝔼\,YY^{𝖳}=2I`$ and $`h(Y|x)=\frac m2\log(2\pi e)`$ give $`I(x;Y)\le\frac m2\log2`$. The best approximation of $`h`$ by functions of $`Y`$ is at least as good as $`\frac12\sum c_iY_i`$, so $`𝔼|𝔼(h|Y)|^2\ge\frac12\|\Pi_Mh\|^2`$. The chain $`x\to Y\to x'`$ gives $`I(x;x')\le I(x;Y)`$. (1.2) follows with $`m\le|\mathrm{Act}(M)|+1`$ and $`32\kappa^2\cdot\frac12d\,\omega=16\kappa^2d\,\omega`$.

(iii) $`V(M)\ge0`$ gives $`D\le\int H_M\,d\nu^M\le\frac12D+\frac12\log\int e^{2H_M}dx`$, so $`𝔼\,D\le2\kappa^2td`$. The mean of the right side of (1.2) is at most $`\kappa^2d(4t+\frac32\log2+2)`$, and $`\frac32\log2=1.0397`$. So $`y(1)\le\frac{5.04}{32}\kappa^2<\frac{\kappa^2}4`$, and $`\frac14\kappa^2d\le N_\delta(A)\,\kappa d`$.

### 3.3 Proposition 2 and Remarks 1, 2

$`(𝔼Z)^2/𝔼Z^2\ge|Q|e^{-F(\kappa^2)}`$; Paley and Zygmund with $`\frac12`$ give the factor $`\frac14`$. The gradient of $`\log Z(Q)`$ is a mean of vectors of length $`\kappa K^{-1/2}|A|^{1/2}=\kappa d^{1/2}`$. After the summation: $`\log2\le\frac{\kappa^2d}{128}`$ and $`\kappa(2d\cdot\frac{\kappa^2d}{64})^{1/2}=\frac{\sqrt2}8\kappa^2d`$; and $`\frac12-\frac1{128}-\frac{\sqrt2}8=0.315`$. The measure $`\nu`$ need not belong to $`P_\delta`$, and the proposition does not say so. Remark 1: Lemma 2.3 of [BE] with $`\mu=dx`$ gives $`8\delta^{-4}D`$. Remark 2: $`\lceil2\pi q/\delta\rceil\le8q/\delta`$, and a sum of at most $`q`$ changes of at most $`\delta/q`$ is at most $`\delta`$.

### 3.4 Lemma 1

Different sums $`z`$ have different sets $`I_z`$. If $`D`$ is shattered and carries a relation, then for $`I_z\cap D=D_+`$ the set $`(I_z\setminus D_+)\cup D_-`$ is a set (as $`D_-\cap I_z=\emptyset`$), has the same sum and a smaller number, because the largest index belongs to $`D_+`$. So shattered sets have no relations. Equal elements $`y_i=y_j`$, elements $`y_i=0`$ and the case $`q=0`$ are covered.

### 3.5 Proposition 3 and Remark 3

(a) Every new step multiplies $`|S|`$ by at least $`1+c`$, $`c=\eta^2/2\le\frac12`$. For $`J=uq`$, $`u\ge1`$: $`\frac c2u\le1+\log u`$. With $`L=\log\frac2c\ge\log4`$ and $`U=\frac{16}cL`$ we have $`\frac c2U=8L`$ and $`1+\log U<3.08+L+\log L<8L`$; since $`\frac c2u-\log u`$ is increasing for $`u\ge\frac2c`$, it follows that $`u\le U`$. For $`J<q`$: $`|S_J|\le2^J\le2^q\le(eU)^q`$. $`\log(eU)\le C_3\log\frac2\eta`$ with an absolute constant. The number $`q`$ of Lemma 1 for $`(y_i)`$ is at most $`q(T)`$, since a family without relations has different elements.

(b) $`\int\chi\,d\sigma=|S|^{-1}\#\{(s,s'):s'=s+\chi\}`$ is real and at least $`1-c`$. (c) $`I(x;Y)=\min_\rho D(\mathrm{law}(x,Y)\|\nu\otimes\rho)\le D(\sigma\|dx)`$ by invariance, for every law $`\nu`$; and $`|\chi(x)-\chi(x+u)|=|1-\chi(u)|`$.

Remark 3: $`\int e^{-|z-1|^2/\eta^2}dx\le0.443\,\eta`$, so $`D(\tau\|dx)\ge\log\frac{0.83}\eta`$. The comparison with [TA], Corollary 6, is right.

### 3.6 Proposition 4

* $`\|h\|^2=\int h\,\mathrm{Re}\,a\,d\nu^M`$ because $`h`$ is a projection. Then $`\int(h-𝔼(h|Y))\,\mathrm{Re}\,a\le C_1\eta`$, and $`2uv\le u^2+v^2`$ gives $`\|h\|^2\le2C_1\eta+𝔼|𝔼(\mathrm{Re}\,a|Y)|^2`$. Summation: $`\omega\le4C_1\eta+\frac1d\int X(x-x')\,d\nu_2`$.
* $`D(\nu_2\|\nu_M\otimes\nu_M)=I(x;x')+2D_M`$. With $`2\kappa^2X`$ the factor $`\frac1{2\kappa^2d}`$ results.
* Expectations, without the exponent: $`𝔼 D_M\le yd`$; $`𝔼\log\iint e^{2\kappa^2X}d\nu_Md\nu_M\le F(3\kappa^2)+2yd`$; $`𝔼\log\sum|\hat\nu_M|^4\le2F(3\kappa^2)+4yd`$ (Cauchy–Schwarz and Young's inequality on $`G\times G`$). So
```math
D^+y\le2C_1\kappa^2\eta+\bigl(1+4\delta^{-4}H(\eta)\bigr)\bigl(y+\tfrac\beta4\bigr),
```
 which is a little stronger than the inequality of the note.
* $`\eta`$ may depend on $`t`$, because Lemma 2.2 of [BE] is applied at one $`t`$ at a time; it does not depend on $`M`$. $`y(0)=0`$, $`0\le y\le\frac12\kappa^2t`$, and $`\beta>0`$ because $`X`$ is not constant and $`\int X=0`$ (strict Jensen). So $`0<z\le1`$, and $`\eta=z(t)`$ is allowed. The case $`\beta=0`$ does not occur.
* $`D^+z\le z\,(2C_1+1+4C_3\delta^{-4}\log\frac2z)\le C_4z\log\frac4z`$. For $`w=\log(4/z)`$ the lower right derivative is at least $`-C_4w`$; so $`e^{C_4t}w`$ is nondecreasing, and $`z(1)\le4(\beta/4)^{\exp(-C_4)}`$. $`\beta_0=4(\kappa^2/16)^{\exp(C_4)}\le\frac14`$ depends only on $`\kappa,\delta,C_1`$.
* After the proof: with at most $`\frac1{2\delta}`$ active characters the Gram matrix of $`1`$ and the active characters has eigenvalues $`\ge\frac12`$, so $`\sum|c_\chi|\le(2\delta)^{-1/2}\sqrt2=\delta^{-1/2}`$. The remark on orthogonal functions and Remark 4 are right.

### 3.7 Proposition 5

* $`𝔼|\sum c_\chi\eta N_\chi|^2=\eta^2\sum|c_\chi|^2`$, since $`𝔼|N_\chi|^2=1`$.
* $`I(x;Y)\le I(x;V)+I(x;Y|V)`$. The noise is independent of $`(x,V)`$, so $`h(Y|x,V)=\sum_\chi\log(\pi e\eta^2)`$. Given $`V`$, $`h(Y_\chi|V)\le\log(\pi e(\eta^2+v_\chi))`$, where $`v_\chi`$ is the conditional variance, because a complex variable with given variance has the largest entropy if it is a circular Gaussian. With $`\log(1+x)\le x`$ and Proposition 3 (c): $`I(x;Y|V)\le\eta^{-2}m\eta_1^2=q`$. As $`q\le m`$, $`\eta_1\le\eta\le1`$.
* $`H(\eta_1)q=C_3q\log\frac2\eta+\frac{C_3}2q\log\frac mq`$.
* $`\varphi(q,m)=q\,(1+\log(1+\frac mq))`$ is a linear function plus the perspective of $`\log(1+\cdot)`$: concave; $`\partial_q\varphi=1+\log(1+r)-\frac r{1+r}>0`$ for $`r=\frac mq`$. So $`\varphi(q,m)\le\varphi(Q_M,m)`$ although $`q\log\frac mq`$ is not monotone. $`Q_M\ge0`$ because $`\hat\nu_M(0)=1`$. $`𝔼Q_M\le4\delta^{-4}(4y+\beta)d`$ by 3.6. Jensen's inequality on $`[0,\infty)^2`$, then $`z\le1`$, give $`16\delta^{-4}zd\log\frac{e(1+C_1)}z`$.
* The remark on the smallest eigenvalue is right (the constant $`c_0`$ is removed by subtracting the mean). $`\prod(1+\delta\varepsilon_j)dx`$ is a maximiser with exactly these active characters.

### 3.8 (2.3) and the examples

* (2.3): the $`2^q`$ sums are different and have coordinates in $`\{-q,\dots,q\}`$.
* Example 1: $`\int\langle k,\theta\rangle^2d\nu_1=\frac{|k|^2}n\int|\theta|^2d\nu_1\le1`$ by symmetry; $`\log\frac1{|B|}=\frac n2\log n+O(n)`$.
* Example 2: $`2\pi/\varepsilon`$ can be an integer because $`[2\pi\sqrt n/\eta,4\pi\sqrt n/\eta]`$ has length at least $`1`$. $`\log|𝒫|\le n\log(4\pi\sqrt n/\eta)\le n\log n`$ if $`n\ge(4\pi/\eta)^2`$. $`|m|\le\pi/n\le\varepsilon/4`$ if $`n\ge64\pi^2\eta^{-2}`$. The mean of $`\langle k,\theta\rangle`$ is $`\langle k,c\rangle+nm=\langle k,c\rangle+s\in2\piℤ`$; its variance is at most $`n\varepsilon^2/4\le\eta^2/4`$; so the mean cosine is at least $`1-\eta^2/8`$. The entropy is at most $`C\frac{s^2}{n\varepsilon^2}\le4C\pi^2\eta^{-2}`$, the same for all cells.
* Example 3: Hoeffding with $`|w_{ij}|\le1`$ and $`2c^{1/2}n`$ gives $`2e^{-2cn}`$; the sum over $`J\le e^{cn}`$ is smaller than $`1`$ for $`n>\log2/c`$. $`\langle\epsilon,z\rangle=\frac\eta{20c^{1/2}}=5\eta`$ for $`c=10^{-4}`$. By concavity $`2\sin\frac{5\eta}2\ge2\eta\sin\frac52=1.197\,\eta`$. $`T_n`$ is finite and the members of a sequence are different, so sequences that cannot be prolonged exist.

### 3.9 Question 1, statements (1) to (5)

(1), (3) right. (2): $`\int\sum w_\chi|\chi-1|^2d\sigma\le\frac{\eta^2}2`$ for the precision $`\eta/\sqrt2`$; the set where the sum is at most $`\eta^2`$ has $`\sigma`$-measure at least $`\frac12`$, and $`\sigma`$ has a density of at most $`e^{Hq}`$. (4): the cube $`|\theta_j|\le\frac\eta n`$ has measure $`(\frac\eta{\pi n})^n`$. For the random vectors: $`p_2=\frac12`$, $`p_\ell\le(\pi\ell/2)^{-1/2}`$ for even $`\ell`$; the two sums are $`n^{1/2}(2s)^{n^{1/2}}2^{-n}`$ and $`3^sn^{-n/4}`$, and both tend to $`0`$ if $`c\log3<\frac14`$; equal vectors are relations with $`\ell=2`$. (5): $`|\theta_j|\le\frac{\pi\eta}2`$. On a component, which lies in a cube that can be lifted to $`ℝ^n`$, $`\langle v_i,\theta\rangle`$ stays in one interval of length $`\pi\eta\le4\eta`$. $`\sum_i\langle v_i,x\rangle^2=n|x|^2`$. The volume of a ball of radius $`4\eta`$ is $`(C\eta)^nn^{-n/2}`$. The pigeonhole bound is $`(\eta/8)^{2n}`$. So the number of components is at least $`(c\eta)^nn^{n/2}`$.

### 3.10 Statement (I) in exponent $`N`$

With $`H=\log N`$ and no term $`C_1\eta`$ the inequality of 3.6 gives $`y(1)\le\frac\beta4\exp(1+4\delta^{-4}\log N)=\frac{\kappa^2}4`$ for the $`\beta`$ of the note. The last step uses (0.1). $`C_0=3`$, $`c_0=\frac14`$, $`K_0=1`$ are right.

### 3.11 Section 3

* (a) If $`b=v+jl`$, $`0<j<p`$, and $`jj'\equiv1`$ modulo $`p`$, then $`l\in j'b+V`$. An order that divides $`N`$ can drop at most $`\log_2N`$ times. (b) The cosets $`2^kb_i+V`$ are different; $`\{2^kb_i\}`$ is quasi-independent. (c) Right. Not only $`q(T_n)`$ but also $`d(T_n\setminus\{0\})`$ has the order $`n\log n`$: the mean of $`|\chi_k(\theta)-1|^2`$ over $`k\in\{-1,0,1\}^n`$ is $`2-2\prod_j\frac{1+2\cos\theta_j}3\ge2-2e^{-|\theta|^2/\pi^2}`$, there are at least $`(cn^{1/2})^n`$ points of $`𝕋^n`$ with mutual distances $`\ge1`$, and Sudakov's inequality gives the lower bound for large $`n`$.
* (d) For a difference of two vectors of the box the lowest coordinate $`\ne0`$ has modulus at most $`2r<4r`$; so $`\theta`$ is injective there. The first measure is symmetric, positive, of mass $`1`$; its transform is $`\frac12(1+\frac1r)^{-|J|}`$ at $`e_i+\sum_Jf_j`$ and has its support in the box. $`\hat\rho_0(1)=1+\frac1{2r}+\frac1{2r}`$, $`\|\rho_0\|=1+\frac1r`$. The product of the two transforms is $`1`$ on $`A''`$, and the norm of the second measure is $`2(1+\frac1r)^r\le2e`$. These are the hypotheses of [TR], Theorem 1; part (b) gives the inequality for all $`\delta>0`$.
* (I) and (II) give a positive answer. Order of the choices: $`\kappa`$ (from $`C_0,s_0`$); $`\delta,\Phi`$ (from $`\kappa`$, by Fact 1); $`\beta,K_0`$ (from $`\kappa,\delta`$); $`c_3`$ (from $`\beta`$ only); $`\delta',\Phi'`$ (from $`c_3`$, by Fact 1); $`K_1`$ (from $`\beta,\delta'`$); then $`A`$. Nothing is used before it is chosen. It is essential, and it is written in (II), that $`c_3`$ does not depend on $`\delta`$. $`F`$ is increasing on $`[0,\infty)`$, since it is convex and $`F'(0)=0`$. The maximal quotient exists because $`d(B)\ge1`$. From the Gaussian to the Steinhaus variables: if $`|B|\le K_*d(B)`$, then $`𝔼\|\sum_Bg_aa\|\ge|B|K_*^{-1/2}`$; the part with $`|g_a|>R`$ contributes at most $`\frac12|B|K_*^{-1/2}`$ for suitable $`R=R(K_*)`$, and the contraction principle gives $`𝔼\|\sum_B\omega_aa\|\ge|B|K_*^{-1/2}/(2R)`$. So the theorems of Rider and Pisier can be used.
* "Layers would give (II)": $`c,C,K_2`$ depend only on $`\beta`$, $`c_1`$ only on $`C`$, and only $`K_3`$ depends on $`\delta`$. $`N_\delta(A'')\le C\,N_\delta(\theta(A''))\le C\,N_\delta(A)<c_1`$; Remark 3 in Section 6 of [LS] with $`L=C`$ gives $`|H_x|<K_3`$ for some $`x`$. So $`K<K_3/c`$. $`0\notin A''`$ is needed and true.

## 4. Second derivations of the critical steps

**4.1 Proposition 3 (b), (c), without the procedure in (a).** Let $`w`$ be a probability law on $`T`$, $`J=uq`$ with an integer $`u\ge1`$, and let $`y_1,\dots,y_J`$ be independent with the law $`w`$. Then $`\prod_i\frac{1+y_i}2=\sum_zr(z)\,z`$, where $`r`$ is a probability law on the set of the subset sums. By Lemma 1 and the inequality of Cauchy and Schwarz $`\int\prod_i|\frac{1+y_i}2|^2dx=\sum r(z)^2\ge(eu)^{-q}`$. As $`|\frac{1+y}2|^2=1-\frac14|1-y|^2`$, the mean over the $`y_i`$ gives
```math
\int e^{-\frac J4\Phi_w}dx\ge(eu)^{-q},\qquad\Phi_w=\sum_{\chi\in T}w_\chi|1-\chi|^2 .
```
By the Gibbs principle there is for each $`w`$ a $`\sigma`$ with $`D(\sigma\|dx)+\frac J4\int\Phi_w\,d\sigma\le q\log(eu)`$. The left side is convex and lower semicontinuous in $`\sigma`$ and linear in $`w`$; by the minimax theorem one $`\sigma`$ is good for all $`w`$. So $`D(\sigma\|dx)\le q\log(eu)`$ and $`\int|1-\chi|^2d\sigma\le\frac4u\log(eu)`$ for all $`\chi\in T`$. With $`u\approx C\eta^{-2}\log\frac2\eta`$ this is Proposition 3 (b) with an entropy bound in place of the density bound. It is enough for (c) and for Propositions 4 and 5. In particular the cost $`q\log\frac C\eta`$ is confirmed.

**4.2 The information in Proposition 5, without the variable $`V`$.** Let $`R`$ be the law of $`Y`$ if $`x`$ has the law $`dx`$, and let $`N_x`$ be the law of $`Y`$ for given $`x`$. Then $`I(x;Y)\le\int D(N_x\|R)\,d\nu^M(x)`$. The density of $`R`$ is a mean of Gaussian densities; restrict it by Jensen's inequality to the points $`x+u`$, $`u\sim\sigma`$, with the price $`D(\sigma\|dx)`$. This gives
```math
D(N_x\|R)\le D(\sigma\|dx)+\eta^{-2}\sum_{\chi\in T}\int|1-\chi|^2d\sigma\le H(\eta_1)q+q ,
```
the same bound as in the note, for each single $`x`$.

**4.3 $`q(T_n)\ge cn\log n`$ without probability.** [TR], Remark 2, gives for $`n=2^t`$ a quasi-independent subset of $`\{0,1\}^n`$ with $`t2^{t-1}`$ elements. For other $`n`$ take the largest $`2^t\le n`$.

## 5. The sentences on what is open or not known

I compared them with the notes that were published on 31 December in the same collection (bounded exponent, supplement 2; short relations and random sets, supplement 2; sets of small doubling; bounded words and small doubling; torsion of bounded rank; limit of the volume method), with [SF] and with `NOTE-LIFTED-RANDOM-SETS.md`.

| Sentence | Still right? |
|---|---|
| Introduction: no answer for $`ℤ`$ or another group in which the question was open | yes |
| Line 37 and line 118, on active characters of $`\nu^M`$ | for single $`M`$ there are simple examples (F6); for the mean over $`M(t)`$ still right |
| Line 91, no bound for the coefficients is known | right; for all $`M`$ no bound independent of $`A`$ exists (F7); another way is in [SF] (F1) |
| Line 109, the open case of the first part | right after the addition F8 |
| Question 1 is open | not answered by any of these notes; a positive case is in [SF], Proposition E (c) (F2) |
| Line 135 ("It is not clear that this would be enough"), line 143 ("I have no estimate for the total price") | nothing on this in these notes |
| (I) is open | yes; known in bounded exponent ([BE]), without short relations ([SR], Theorem 1), and in torsion-free groups with (F) ([SF], Theorem B) |
| (II) is open | yes; in exponent $`N`$ [BE], Theorem 3 with Fact 2, is a statement of this kind, with $`\log\lvert\langle B\rangle\rvert`$ in place of $`d(B)`$ and with constants that depend on $`N`$ |
| Test case at the end of Section 3 | yes. The new notes give only necessary conditions for (S) or statements on other groups; [SF] concerns only the first part. See F3 |
| Section 4 | yes; see F9 |

For Question 1 I made two short searches on arXiv, no systematic search. I found only bounds with the additional factor $`\log q`$ (F10). By hand I tried lattice points of convex bodies, the roots $`e_i-e_j`$ and $`\pm e_i\pm e_j`$, sparse sign vectors and variants of the Hadamard example. I found no counterexample and no proof.

## 6. Quotations

Compared with the sources, with the hypotheses at the place of use: [BE], Section 0, Facts 1 and 2, Theorems 2 and 3, Lemmas 2.1 to 2.3 and 3.3, Sections 2.5 and 7; [TR], Theorem 1 (b), Theorem 2 with its corollaries, Fact 3, Corollary 5, Remark 2, Section 4 and the theorem of Pisier in the proof of Corollary 3; [LS], Theorem E and Section 6, Remark 3; [SR], Section 0, (4.1), Theorem 1; [QR], Theorems 1 and 2; [TA], Corollary 6. All quotations are right. I did not check the proofs in these sources again.

## 7. Tests (numerical evidence, not proof)

The scripts and their outputs are in `checks/method-stops/`; `maximiser.py` and `t1_helpers.py` there contain functions that several scripts use.

| Script | What was tested | Result |
|---|---|---|
| `t1_lemma1_prop3.py` | Lemma 1 for 4000 random families in 10 groups, by complete enumeration; the procedure of Proposition 3 in 11 cases, $`\eta`$ from $`1`$ to $`\frac14`$ | no violation; equality in Lemma 1 in 1160 cases; all bounds hold |
| `t2_maximiser.py` | $`\nu^M`$ in $`ℤ/11`$, $`ℤ/31`$, $`(ℤ/5)^2`$, $`(ℤ/2)^4`$, $`ℤ/101`$ (convex dual problem, with duality gap): (1.2) in all five groups; the bound for $`q(\mathrm{Act}(M))`$ in the first four, for $`\vert \mathrm{Act}(M)\vert \le14`$; the second order lower bound for $`V`$ in $`ℤ/11`$ and $`(ℤ/5)^2`$ | all hold, the last one up to an error of third order |
| `t3_single_M.py` | the examples of F6 and F7 (a) with the maximisation program | as predicted |
| `t4_examples.py` | constants of Examples 2 and 3, $`p_\ell`$ for even $`\ell\le4000`$, sizes in Question 1 (4), (5), Section 3 (d) for five pairs $`(m,r)`$ | as stated |
| `t5_prop4.py` | the single inequalities of Propositions 3 (c) and 4 in $`ℤ/31`$, $`ℤ/61`$, $`\eta=1,\frac12,\frac14`$ | all hold |
| `t6_slice_exact.py` | F7 (b) in exact rational arithmetic, $`n=4k`$, $`k`$ odd, $`12\le n\le156`$, and $`n=204,300,404`$ | all other coefficients are smaller than $`\frac14`$ |
| `t7_explicit_maximiser.py` | the measure of F6 (c) for $`n\le3`$, several $`m`$, $`\delta=0.1,0.3,0.6`$ | positive density, coefficients and entropy bound as proved |

Observation without proof: for random $`M`$ in the small groups of `t2` the mean of $`|\mathrm{Act}(M)|/(2\kappa^2d)`$ was between $`0.78`$ and $`4.38`$. In the same runs the largest sum in (2.1) was $`3.9`$, and the largest value of $`(\sum|c_\chi|^2)^{1/2}`$ was $`1.0`$. The groups are small, and the hypothesis of Proposition 1 on $`F(32\kappa^2)`$ was not checked in these runs. So this says nothing for or against (1.1) or a bound in the mean.

## 8. Limits of this audit

This is the reading of one AI agent. Explicit constants were checked only where the note states them. Absolute constants were not computed. The proofs in [BE], [TR], [LS], [SR], [QR], [TA] and [SF] were taken as given. The tests use small examples. The question of Pigno and Saeki, the statements (I) and (II) and Question 1 are not decided here.
