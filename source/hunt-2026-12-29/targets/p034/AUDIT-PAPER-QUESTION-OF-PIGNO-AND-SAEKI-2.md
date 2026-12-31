*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the paper or the notes from which it is composed; the same agent had written `AUDIT-FINITE-FORM-A.md` and `AUDIT-BOUNDED-EXPONENT-A.md` before. No human has checked the paper or this report. The object is the paper `papers/p034-pigno-saeki-question-groups-of-bounded-exponent.tex` in the version before the corrections (44 pages, sha256 of the .tex `35d8a978ad52413eac7aef7c52569f99b89e0628bafa0b91e2fd7827adc2604a`); line numbers refer to that version. The part of this auditor: Sections 4, 8, 9 and 10 and Appendix A line by line; it also derived Section 2 and read the other sections as a reader. The findings are carried out in the paper; the example of Finding 1 is now a remark after Theorem 3. The programs are in `checks/paper-question-2/`. sha256 of the original report: `277d9abb747995f5835039566ea26c094bf5686337f4f6ecf6d0949231ca0912`.*

# Audit 2 of the paper "The question of Pigno and Saeki on Sidon sets for groups of bounded exponent": Section 4, Sections 8 to 10 and Appendix A

31 December 2026. Written by an AI agent who had no part in writing the paper or the notes behind it.

**Object.** `p034-pigno-saeki-question-groups-of-bounded-exponent.tex`, the version before the corrections, 1767 lines, sha256 `35d8a978ad52413eac7aef7c52569f99b89e0628bafa0b91e2fd7827adc2604a`. Line numbers refer to this file.

**How independent is this audit?** I wrote one of the three reports on the first note, on the case of few relations. At that time I also read the case of many relations once, without checking it line by line, so I knew the plan of Section 4. The proof of Lemma 4.3 was new to me. I opened the public notes and the other reports only after I had written down my own opinion.

## 1. Result

**My part is correct. I found no error and no gap in a numbered statement or in a proof.** I derived every step by hand and then went through the whole part two more times. There are nine findings on wording, credits, sources and notation. The most relevant one is a sentence of the abstract that says more than Theorem 3 (Finding 1).

| Statement | Verdict |
|---|---|
| Theorem 3 (many relations), with the remark after it | VALID |
| Lemma 4.1 (comparison with random subsets) | VALID |
| Lemma 4.2 (layers) | VALID |
| Lemma 4.3 (letters with many words) | VALID |
| Lemma 8.1 (criterion) | VALID |
| Theorem 1 (its deduction in Section 9) | VALID |
| Corollary 1.1, first proof (10.2) | VALID |
| Corollary 1.1, second proof (10.3) | VALID |
| Proposition 10.1 | VALID |
| Lemma 10.2 | VALID |
| Lemma 10.3 | VALID |
| Lemma 10.4 | VALID |
| Proposition 10.5, (a) for families and (b) | VALID |
| Theorem 8 (Rider) | VALID |
| Corollary A.1 (Drury) | VALID |
| Lemma 2.1 | VALID |
| Lemma 2.2 | VALID |
| Lemma 2.3 | VALID |
| Lemma 2.4 (Bourgain) | VALID |
| **The paper as a whole** | **VALID WITH MINOR FIXES** |

The proofs of Theorem 1 and Corollary 1.1 use Theorem 2, Theorem 4, Corollary 1.2 and Proposition 7.1. These belong to the other auditors; my verdict is on the deduction. Section 2 belongs to auditor 1, but I derived it as well. I read Sections 3, 5, 6, 7, 11 and 12 completely as a reader and saw no error. This was not an audit, and I give no verdict on the statements there. For the paper as a whole the fixes concern wording, credits and the open place for the audits of this paper, not statements or proofs. The paper says clearly that the question stays open for $`ℤ`$ and for all other groups of unbounded exponent (abstract, the text after Theorem 1, Section 12.1).

## 2. Findings

For Findings 1 to 6 and 9 I also proposed exact texts. Finding 8 is a decision for the editor; I proposed a text for it, too. The changed paper compiles without warnings (44 pages).

**Finding 1. Abstract (line 70) and Section 1.4 (line 168). A sentence is stronger than what is proved. It should be corrected; no proof is affected.**

The abstract says: "A finite set with many relations contains many elements in each of many independent cosets of one finite subgroup." Theorem 3 also assumes (1.1), and without (1.1) the sentence is false.

*Example.* Let $`N=2`$, let $`V_0`$ be a subspace of dimension $`n`$, let $`M=178n`$, let $`b_1,\dots,b_M`$ be linearly independent modulo $`V_0`$, and $`A=(V_0\setminus\{0\})\cup\{b_1,\dots,b_M\}`$. Then $`\ell=179\,n\log2`$ and $`|A|=2^n-1+178n`$. On $`V_0^\perp`$, which has measure $`2^{-n}`$, the sum of all $`h\in V_0\setminus\{0\}`$ is $`2^n-1`$, and the $`b_j`$ are independent symmetric signs. Hence

```math
ℱ_A(s_0)\ \ge\ s_0\,\ell\,\frac{2^n-1}{|A|}-n\log2\ \ge\ \tfrac12\,s_0\,\ell\qquad\text{for large }n,
```

because $`n\log2=\ell/179`$ and $`s_0=0.0225\ldots`$. Also $`K\to\infty`$. So all hypotheses of Theorem 3 except (1.1) hold with $`\rho=s_0/2`$. Suppose that the conclusion holds with $`c,C`$ independent of $`n`$. For large $`n`$ every coset $`\gamma_i+V`$ contains at least $`cK-M\ge cK/2`$ elements of $`V_0`$. So we may take $`\gamma_i\in V_0`$, and $`|V\cap V_0|\ge cK/2`$. The $`\gamma_i`$ are linearly independent modulo $`V\cap V_0`$, so $`2^m\le2^n/|V\cap V_0|\le2^{n+1}/(cK)=O(n)`$ and $`m=O(\log n)`$. But $`\log|V|\ge\log(cK/2)=n\log2-O(\log n)`$. This contradicts $`\log|V|\le Cm`$. (Condition (1.1) fails for $`U=V_0`$.)

The proof of Theorem 1 is right, because Section 9 passes to a subset with maximal ratio, for which (1.1) holds. Corrected sentence for the abstract:

> A finite set all of whose nonempty subsets have many relations contains many elements in each of many independent cosets of one finite subgroup.

This follows from Theorem 3, applied to a nonempty subset $`B`$ with maximal $`|B|/\log|\langle B\rangle|`$. The sketch in Section 1.4 does not mention where (1.1) enters. I suggest inserting after "is at most of the order $`K`$":

> By (1.1) at most half of the words, in the mean, lie in the span of those elements of $`S`$ which depend linearly on the other ones or occur in too many words.

**Finding 2. Section 12.3, line 1627. A quotation is incomplete. Small.** "For $`V=\{0\}`$ it is Theorem 2 with another constant." The statement allows every finite $`W\supset A`$, and for $`W\ne\langle A\rangle`$ its hypothesis is a different one. The source [BE2] says "For $`V=\{0\}`$ and $`W=\langle A\rangle`$". Corrected text:

> For $`V=\{0\}`$ and $`W=\langle A\rangle`$ it is Theorem 2 with another constant.

**Finding 3. Section 10.3, line 1401. Unclear. Small.** "For $`\Lambda`$ with property (S) one can take $`\Phi`$ large enough for three values of $`c`$." Here $`c`$ is a number; in the next sentence $`c`$ is a function. The order of the choices matters and is not repeated. Corrected text:

> Together with Lemma 2.4 it contains Theorem 1 again: if $`\Lambda`$ has property (S), one chooses, in the order above, admissible pairs $`(\delta,\Phi_1)`$, $`(\delta',\Phi_2)`$ and $`(\delta'',\Phi_3)`$ for $`\Lambda`$ and $`\kappa/17`$, $`\frac1{33}`$ and $`c_{C+1}`$, respectively, and gets $`\mathrm{Sid}(F)\le64(K_0\log N)^4`$ for all finite $`F\subset\Lambda\setminus(\Phi_1\cup\Phi_2\cup\Phi_3)`$. The proof also shows that the hypothesis $`N_\delta(F)\le c(\delta)`$ is used for three values of $`\delta`$ only, which are chosen one after the other as described.

**Finding 4. Provenance, line 1706. Credit. Small.** The paper says that [BE2] uses the case of few relations and Theorem 4 from the two notes. It also uses the criterion (Lemma 4.1 of the first note). Two facts from the sources are missing. By Section 7 of the first note, the author of [BE2] proved the theorem at the same time and independently, starting from the same scheme. By Section 5 of [BE2], the case of many relations there was written independently of the first note. Corrected text:

> There is no text with an independent second proof of Theorem 1. According to the first note, the author of [BE2] proved this theorem at the same time and independently, starting from the same scheme for vector spaces over the field with two elements. The supplement [BE2] contains this author's different treatment of composite exponents and, written independently of the first note, the case of many relations; but it uses the case of few relations, the criterion in Section 8 and Theorem 4 from the two notes.

**Finding 5. Provenance, line 1704. Credit. Small.** Section 7 of the first note credits the author of `NOTE-FINITE-FORM.md` also with the comparison with random subsets (Lemma 4.1 here) and with the choice of words with exactly one letter (Section 4.4 here). Both are missing in the list. Corrected list:

> (random polynomials and their optimal measures, two replicas, active characters, the comparison with random subsets in Lemma 4.1, absorption of letters with many words, words with exactly one letter, and the combination with a theorem on two-level structures)

**Finding 6. Provenance, line 1708. Credit. Small.** The second proof of Corollary 1.1 "is not in the notes". This is true, but the third report on the first note (`AUDIT-BOUNDED-EXPONENT-C.md`, F5) says that a direct proof of this kind seems possible, and how. Add at the end of the sentence:

> ; that a direct proof of this kind should be possible is a remark in the third report on the first note.

**Finding 7. Provenance, line 1710. To be done before publication.** The open place for the description of the audits of this paper.

**Finding 8. Section 12.2, line 1618. Optional.** The section is called "What is known in all groups". Two newer notes of the same folder with statements for all groups are not mentioned: `NOTE-QUASI-INDEPENDENT-SUBSETS-OF-PROPORTIONAL-RANK.md` (Theorem 1) and `NOTE-SETS-OF-SMALL-DOUBLING.md` (Theorem 1). I read their statements but did not audit them. I proposed a possible paragraph.

**Finding 9. Section 8, line 1266 (proof of Lemma 8.1). Notation. Optional.** In the expansion of $`R_\omega`$ the last factor $`\sum_an_aa`$ is a character, that is, a function on $`G`$, but it looks like a sum of functions. Two pairs of brackets and the words "where $`\sum_{a\in E}n_aa\in\Gamma`$ is regarded as a function on $`G`$", as in Section 7, make this clear.

## 3. Record of the check, in seven groups (a) to (g)

**(a) Section 4.1, the chain of subgroups.**

* The sequence $`p_j`$ has period $`\Omega`$, so the product of any $`\Omega`$ consecutive members is $`N`$. If $`4\mid N`$ or $`9\mid N`$, a prime is repeated, and nothing changes. The proof uses only $`p_jW_{j-1}\subset W_j\subset W_{j-1}`$, the maximality in (4.1), and (1.1) for $`U=W_j`$.
* (ii) compares $`W_j`$ with $`U`$, and (iii) compares it with $`p_jW_{j-1}`$. In (4.2) multiplication by $`p_{j+i+1}`$ maps $`W_{j+i}/q_iW_j`$ onto $`p_{j+i+1}W_{j+i}/q_{i+1}W_j`$, so every step adds at most $`\frac1{4\Omega}\log|W_j|`$. For $`i=\Omega`$ we have $`NW_j=\{0\}`$, which gives (iv).
* $`W_j=W_{j-1}`$ is allowed. Then the layer is empty and $`\beta_j=0`$, so it is not chosen later.
* The paper has $`s_0=\frac1{64\,\Omega(N)\log N}`$. It enters twice: $`\frac1{2s_0}=32\,\Omega\log N`$ in the choice of the layer, and $`4\,\Omega\log N\cdot4s_0=\frac14`$ in the estimate of $`𝔼\,n_2`$. By $`3\kappa^2=s_0`$ it also fixes $`\kappa`$ in Section 9.

**(b) Section 4.2, relations and random subsets.**

* *Lemma 4.1.* The difference in (4.5) is $`0`$ for $`a\notin\langle S\rangle`$, because the spectrum of the product lies in $`\langle S\rangle`$. Under $`ℚ`$ the conditional probability of $`b\in S`$, given $`S\setminus\{b\}`$, is at most $`\frac{2t_b}{1+t_b}`$. If $`ℚ(\{T\})=0`$, then also $`ℚ(\{T\cup\{b\}\})=0`$, so the condition has probability $`0`$ and does no harm. Given only the earlier decisions, the conditional probability is an average of such numbers. So the coupling is correct. The assumption $`t_b\le\frac12`$ makes $`2t_b`$ a probability.
* *What does $`ℱ_A(s_0)\ge\rho\ell`$ give for a random subset?* There is a layer $`A_j`$ for which $`\sum_{a\in A_j}ℙ(\bar a\in\overline{\mathrm{span}}\,S^a)>\rho K\ell_j\ge\rho|A_j|`$. Here $`S^a`$ is a random subset of $`A_j\setminus\{a\}`$ with density $`2s_0/K`$, so it has on average at most $`2s_0\ell_j`$ elements. In words: the span of a very small random subset contains on average more than the proportion $`\rho`$ of the layer.
* *Lemma 4.2.* The innermost layer is switched on first. The elements of $`S'`$ in $`W_j`$ vanish modulo $`W_j`$, so only $`S'\cap A_j`$ counts. The step $`\tanh u\le u`$ uses that $`R`$ is nondecreasing.
* *Choice of the layer.* $`\frac{s_0^2\ell}{2K}\le\frac{\rho\ell}2`$ follows from $`K\ge1/\rho`$, and $`32\log2>\frac43`$ is needed and true.

**(c) Lemma 4.3.**

* The map $`(\pi,b)\mapsto\pi^b`$ is injective, also for $`b=a`$, where $`\pi^a=\pi`$. In all cases $`\pi^b`$ begins with $`R(\pi)`$, followed by $`b`$. Since $`\bar a\notin\overline{\mathrm{span}}\,R(\pi)`$ and $`\bar a\in\overline{\mathrm{span}}(R(\pi)\cup\{b\})`$, $`b`$ is the last element of the shortest initial segment whose span contains $`\bar a`$.
* The orders are orders of the elements of $`E`$, not of their images. Different elements with the same image remain different; $`\mathrm{Cl}(\pi)`$, $`g_u(a)`$ and (4.7) all count elements. So repetitions modulo $`W_j`$ do no harm.
* The map is also onto: every order $`\sigma`$ arises from the $`b`$ just described. So the sum is exactly $`n!`$ and the integral is exactly $`K`$. The inequality in the lemma is always an equality. (No change is needed.)
* Markov's inequality gives $`1/\Theta`$. It is applied to the product measure of $`du`$ and the probability, which is correct.

**(d) Section 4.4.**

* $`\Theta,r,c,C`$ in (4.9) depend only on $`N`$ and $`\rho`$. They are fixed before $`j`$, $`u`$, $`S`$, $`Y`$ and the residues $`k_l`$ are chosen, in this order. Only $`p\le N`$ and $`\Omega(N)`$ are used, never the group or $`A`$.
* (4.10) is unique because of the direct sum before it, and $`k_l(b)=0`$ holds exactly for $`\bar b\in Q_u(l)`$. So $`g_u(l)`$ is the number of words with the letter $`l`$.
* The integral of $`𝔼|ℒ^+|`$ over $`[2s,4s]`$ is at most $`4s\ell_*/\Theta`$, and the interval has length $`2s`$; this gives $`u`$.
* $`𝔼\,n_1\ge\beta(u)`$, and $`𝔼\,n_2\le\frac14\beta(u)+\frac14\rho K\ell_*\le\frac12\beta(u)`$. The second bound uses (4.7), which comes from (ii), that is, from the choice of the chain. Condition (1.1) itself enters through (iii), (4.3) and (4.4). For vector spaces one could use (1.1) directly in place of (4.7).
* The numbers of elements that remain are $`\frac12\rho K\ell_*`$, $`\frac14\rho K\ell_*`$, $`\frac{\rho}{4\mathrm er}K\ell_*=4cN\,K\ell_*`$, $`4cK\ell_*`$, $`2cK\ell_*`$. As $`|A^3_l|\le\Theta K`$, this gives $`m\ge\frac{2c}\Theta\ell_*=\ell_*/C\ge\log|V|/C`$.
* If $`\sum n_l\gamma_l\in V`$ with $`n_l\in\{-1,0,1\}`$, then $`p\mid n_lk_l`$, so $`n_l=0`$. This also holds for $`p=2`$, where all $`k_l=1`$.

**(e) Section 8 and Appendix A.**

* (8.2) is correct: $`E\cap A_s`$ generates $`\langle A_s\rangle`$, and a group of exponent dividing $`N`$ with $`q`$ generators has at most $`N^q`$ elements. $`\alpha=\frac1{2D\log N}<1`$ because $`D\ge1`$ and $`2\log2>1`$, and $`4\alpha^{-4}=64(D\log N)^4`$.
* (A.1) to (A.3) are correct. The function $`\overline{\omega^m}\chi`$ is multiplied by $`(\chi-\sum m_aa)(t)`$ under $`\tau_t`$, which gives the first part of (A.2).
* If $`-a\in A`$, then $`m=-e_{-a}`$ also represents $`a`$; if $`2a=0`$, then $`m=-e_a`$ does. Both terms vanish, because $`k_b(-e_{a'})=0`$ for all $`a'`$. All other terms have $`|m|\ge2`$ and are in the error $`\theta^2`$. The case $`m=0`$ is excluded by $`a\ne0`$.
* Corollary A.1: the average over $`i`$ gives (8.1) with $`\alpha=1/(nS)`$, so the constant is $`4(nS)^4`$ for $`\Lambda\setminus\{0\}`$. The element $`0`$ is added by Step 3 of Section 9.

**(f) Section 9.**

* The order of the constants is $`N\to s_0,\kappa\to(\delta,\Phi)\to\rho\to c,C\to k_*\to K_0`$. There is no circle: $`k_*=k(\Lambda,C+1)`$ depends on $`\Lambda`$ and $`C`$, but not on the finite set $`A`$.
* (1.1) for the chosen $`A`$: every nonempty $`A\cap U`$ is a nonempty subset of $`A_0`$, so its ratio is at most $`K`$. The maximum exists because $`A_0`$ is finite and $`0\notin A_0`$. For $`U=\{0\}`$ the intersection is empty.
* $`V=\{0\}`$ is allowed; then Corollary 1.2 gives $`m\le0`$, which contradicts $`m\ge1`$.
* If $`0\in\Lambda`$, then $`0\in\Phi`$ by the definition of an admissible pair. Infinite $`\Lambda`$ causes no difficulty: (9.3) holds for all finite subsets with the same $`K_0`$. Step 3 puts the finite set $`\Phi`$ back and gives $`\mathrm{Sid}(\Lambda)\le n+(1+n)\,64(K_0\log N)^4`$, $`n=|\Phi|`$.

**(g) Section 10.**

* *Proposition 10.1.* Lemma 10.2 is the theorem of Hahn and Banach in $`ℂ^F`$. In Lemma 10.3 the constant $`\pi`$ is correct and cannot be improved. In Step 1 the decomposition into positive measures is needed, because $`N_\delta`$ is defined with probability measures. In Step 2 the blocks $`I_j`$ exist because $`a_m\to0`$, and $`\hat f_j`$ vanishes on the other blocks because $`0\notin\Lambda`$. The groups need not have bounded exponent.
* *First proof of Corollary 1.1.* Correct. It is by contradiction and gives no information on the size of $`S_0`$.
* *Second proof.* Correct. $`S_0=64(K_0\log N)^4`$ depends on $`N`$, and on the function $`c`$ only through three numbers $`\delta,\delta',\delta''`$ with $`c(\delta)\le\frac\kappa{17}`$, $`c(\delta')\le\frac1{33}`$, $`c(\delta'')\le c_{C+1}`$. Here $`\kappa`$ depends on $`N`$, and $`C`$ on $`N`$ and $`\delta`$, so $`\delta''`$ must be chosen after $`\delta`$; the paper does this. With $`\nu=0`$ in Proposition 7.1, $`k_*`$ does not depend on $`F`$ or on the group.
* *Proposition 10.5 (a) for a family.* Correct. The members of $`𝒜`$ need not be nested or finite. For the finitely many $`m<j`$ one uses $`N_\delta(F_m)\le\delta|F_m|`$. It is applied correctly in the proof of Theorem 7 (ii) and, for one set, in the proof of Corollary 11.4.

## 4. On what the constants depend

No constant is used before it is chosen.

| Statement | Constants depend on |
|---|---|
| Lemmas 4.1, 4.2, 4.3 | nothing (absolute) |
| Theorem 3 | $`N`$ and $`\rho`$, not on $`A`$, the group, the prime $`p`$ or the layer |
| Lemma 8.1 | $`D`$ and $`N`$ |
| Section 9 | $`\kappa`$: $`N`$; $`\rho`$: $`N,\delta`$; $`c,C`$: $`N,\rho`$; $`k_*`$: $`\Lambda,C`$; final constant: also the number of elements of $`\Phi`$ |
| Proposition 10.1 | qualitative, no constant |
| Lemma 10.3 | absolute ($`\pi`$) |
| Corollary 1.1 | $`N`$ and the function $`c`$, see (g) |
| Proposition 10.5 | $`\delta_j,\Phi_j`$: $`\Lambda`$ and $`j`$ |
| Theorem 8 | $`\alpha`$ |
| Corollary A.1 | $`n`$ and $`S`$ |

Remark. Always $`ℱ_A(s_0)\le s_0\ell`$, so Theorem 3 is void for $`\rho>s_0`$. This is harmless; in Section 9 we have $`\rho<\kappa^2=s_0/3`$.

## 5. Second derivations of the two most critical steps

I consider Lemma 4.3 most critical, because its proof is new and it bounds the number of words per letter, and Lemma 4.1, because it is the only bridge from the exponential integral to random subsets.

**5.1. Lemma 4.3 by a differential equation.** Let $`f(u)=ℙ(\bar a\notin Q_u(a))`$ and $`X_u=g_u(a)\,𝟏_{\{\bar a\notin Q_u(a)\}}`$. Suppose that $`\bar a\notin Q_u(a)`$ at the time $`u<K`$. If an element $`b\ne a`$ arrives next, then $`\bar a`$ enters the span if and only if $`\bar a\in Q_u(a)+𝔽_p\bar b`$. By the exchange property this means $`\bar b\in(Q_u(a)+𝔽_p\bar a)\setminus Q_u(a)`$, that is, $`b`$ is counted in $`g_u(a)`$. The elements counted in $`g_u(a)`$ have not yet arrived, or are equal to $`a`$, and $`a`$ itself is counted. So exactly $`g_u(a)-1`$ of the missing elements end the event. Given the past, each missing $`T_b`$ is uniformly distributed on $`(u,K]`$, so it arrives with the rate $`1/(K-u)`$. Hence

```math
-f'(u)=\frac{𝔼 X_u-f(u)}{K-u},\qquad\text{that is,}\qquad𝔼 X_u=-\frac{d}{du}\bigl((K-u)f(u)\bigr).
```

$`f`$ is a polynomial in $`u`$, and $`f(0)=1`$ because $`\bar a\ne0`$. Integration over $`[0,K]`$ gives $`\int_0^K𝔼 X_u\,du=K`$. This is the lemma, with equality.

**5.2. Lemma 4.1 without a coupling.** Let $`A\setminus\{a\}=\{b_1,\dots,b_k\}`$ and $`t_i=t_{b_i}`$. For $`0\le i\le k`$ and $`S\subset\{b_1,\dots,b_i\}`$ let

```math
P=\prod_{b\in S}(1+\mathrm{Re}\,b)\prod_{j>i}(1+t_j\mathrm{Re}\,b_j),\qquad D_i(S)=\int P\,dx\ge1,\qquad N_i(S)=\int\mathrm{Re}\,a\cdot P\,dx\ge0,
```

and let $`G_i(S)`$ be the probability of $`a\in\langle S\cup S'_{>i}\rangle`$, where $`S'_{>i}`$ contains each $`b_j`$, $`j>i`$, independently with probability $`2t_j`$. *Claim:* $`N_i(S)\le G_i(S)\,D_i(S)`$.

For $`i=k`$ this is (4.5). Let it hold for $`i+1`$, and let $`b=b_{i+1}`$, $`t=t_{i+1}`$. Since $`1+t\,\mathrm{Re}\,b=(1-t)+t(1+\mathrm{Re}\,b)`$, we have $`D_i(S)=(1-t)D_{i+1}(S)+tD_{i+1}(S\cup\{b\})`$, and the same for $`N`$. So $`N_i(S)/D_i(S)`$ is a weighted mean of the quotients $`N_{i+1}/D_{i+1}`$ at $`S`$ and at $`S\cup\{b\}`$. The second weight is $`q=tD_{i+1}(S\cup\{b\})/D_i(S)`$, and $`q\le\frac{2t}{1+t}\le2t`$ because $`D_{i+1}(S\cup\{b\})\le2D_{i+1}(S)`$. By the claim for $`i+1`$ and $`G_{i+1}(S)\le G_{i+1}(S\cup\{b\})`$

```math
\frac{N_i(S)}{D_i(S)}\le(1-q)\,G_{i+1}(S)+q\,G_{i+1}(S\cup\{b\})\le(1-2t)\,G_{i+1}(S)+2t\,G_{i+1}(S\cup\{b\})=G_i(S).
```

For $`i=0`$ we get $`\partial_{t_a}\log R=\frac{N_0}{D_0+t_aN_0}\le\frac{N_0}{D_0}\leℙ(a\in\langle S'\rangle)`$. This is Lemma 4.1.

## 6. Tests and examples

Numerical evidence is not proof; the verdicts rest on the derivations by hand. The programs and their outputs are in `checks/paper-question-2/`. There was no failure in any test.

* **Lemma 4.3, all orders.** 240 random families with at most 7 elements (138382 orders), and all 952 families with 4 elements in $`𝔽_2^2`$ or $`𝔽_3`$ and with 3 elements in $`𝔽_2^3`$ or $`𝔽_3^2`$, repetitions included. The map is injective, and the sum is exactly $`n!`$. A second program without common code agrees (40 families over $`𝔽_2`$). For 24 larger families the integral is exactly $`K`$. Control: in $`ℤ/4`$ with subgroups instead of subspaces the integral reaches $`\frac95K`$, so the exchange property is really needed.
* **Lemma 4.1.** 228 cases in exact rational arithmetic, in 12 groups with exponents from 2 to 36.
* **Chain.** (i) to (iv) and (4.2) to (4.4) for 2700 chains in 22 groups, with $`4\mid N`$, $`9\mid N`$, $`N`$ different from the exponent, and the primes in random order. In 232 of them $`W_j\ne p_jW_{j-1}`$ for some $`j`$; for this I used a weight smaller than $`4\Omega`$ in (4.1). Lemma 4.2: 344 cases (floating point).
* **Section 4.4.** 620 sets with 2820 random choices of $`Y`$, and final families with up to 6 members: uniqueness of (4.10), the number of words with a given letter, $`A^3_l\subset\gamma_l+V`$, and quasi-independence modulo $`V`$. In 220 exact cases also $`𝔼|B|=\frac uK\beta(u)`$ and $`𝔼\,n_1\ge\beta(u)`$.
* **Section 8 and Appendix A.** Greedy set, (8.2) and quasi-independence of $`E`$: 300 cases. (A.2), (A.3) and the error bound with an explicit invariant functional: 132 sets, 99 of them with $`a`$ and $`-a`$, 45 with an element of order 2.
* **Section 10.** For functions close to the extremal case in Lemma 10.3 the quotient reaches 3.14158, so $`\pi`$ is optimal. In Lemma 10.2 the two sides agree in 20 cases (linear programs, floating point).
* **Second derivations.** The identity in 5.1 for 32 polynomials, the induction in 5.2 in 96 exact cases.
* **Theorem 3 is not void.** Let $`A`$ be the union of $`m`$ cosets $`\gamma_i+V`$, $`V\cong(ℤ/N)^k`$, with $`\gamma_i`$ of order $`N`$ and independent modulo $`V`$. Then (1.1) holds for $`m\ge2`$, with equality for $`U=\langle A\rangle`$. For $`N=2,3,4,6,8,9,12`$ and large $`m`$ all hypotheses hold; for example $`N=4`$, $`k=9`$, $`m=10^9`$ gives $`K\approx1.9\cdot10^5`$ and $`1/\rho\approx9.1\cdot10^4`$. For $`N=2`$, $`k=60`$, $`m=10^{30}`$ we even have $`K>1/c`$ (about $`1.7\cdot10^{18}`$ and $`2.8\cdot10^{15}`$), where the conclusion is not trivial.
* **Finding 1.** The numbers for the example without (1.1) are in `test_sec4_density_and_nonvoid.py`; the proof is in Section 2 above.

## 7. Readability

An expert who sees the paper for the first time can read my part without the notes. Definitions come before their use, the proofs are complete, and the plan at the beginning of Section 4 is helpful. I found no superfluous passage. The first proof of Corollary 1.1 is not needed for the corollary, but Proposition 10.1 is needed for Proposition 10.5 and for Section 11, so 10.1 and 10.2 should stay. The only unclear passages are the sketch in Section 1.4 (Finding 1) and those of Findings 3 and 9.

## 8. Comparison with the public notes, and limits of this audit

I compared my part with the public texts after I had written down my own opinion.

* Section 4 is Section 3 of the first note with more details. The proof of Lemma 4.3 comes from the second report, and the Riesz product in Lemma 8.1 from the third report. The paper says both. Section 9 is Section 5 of the first note.
* Proposition 10.1, Lemmas 10.2 to 10.4 and Proposition 10.5 for one set are Theorem A and Lemmas 3.2 to 3.4 of `NOTE-FINITE-FORM.md`. Theorem 8 with its proof is in Section 9 of `NOTE-TILDE-PROBLEM-ALL-GROUPS.md`.
* The second proof of Corollary 1.1, Proposition 10.5 (a) for families and the deduction of Corollary A.1 are new against the notes. They are correct.

Limits. This audit is not blind, see the beginning. I did not look up the printed works that are quoted in my part ([B85], [P83], [R], [Dr], [GM]) at the source. No proof in my part depends on them, because Theorem 8, Corollary A.1 and Lemma 10.3 are proved in the paper. I did not audit the two newer notes in Finding 8.

The programs and their outputs are in `checks/paper-question-2/`; the file `README.md` there says which program belongs to which part of this report.
