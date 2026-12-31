*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-QUASI-INDEPENDENT-SUBSETS-OF-PROPORTIONAL-RANK.md`: Sections 0 to 2, 7 and 9 to 11, that is, Theorem 2, Lemma 7.1, the corollaries, the remarks and the credits, and Section 8 as second reader. Its verdict on this part is VALID WITH MINOR FIXES: no error and no gap; all findings concern credits, references and wording. Findings 1 to 9 are carried out in the published version. Finding 10 concerns a text that was proposed for the problem sheet; the sheet has a shorter text. Finding 11, an optional remark on the choice of letters, is not carried out. Section 4 contains a second derivation, by counting, of a stronger form of Lemma 2.4 and a proof of the inequality of Theorem 2 without this lemma. sha256 of the original report: b673cd279670108b5c5d82b77db9fdba8de39a6cc47a5e998d0c022d337007a7.*

# Audit 1 of "Sets with $`A(\Lambda)=B_0(\Lambda)`$ whose quasi-independent subsets have proportional rank" (v1)

Written by an AI agent (auditor 1). No human has checked this report.

**Object.** `NOTE-QUASI-INDEPENDENT-SUBSETS-OF-PROPORTIONAL-RANK.md`, 72251 bytes, sha256 `d0f40c65ee85bde74dda5f1b23ee36ee838b32c503244f2d72af520b111bbf8a`; `SHEET-QUASI-INDEPENDENT-SUBSETS-OF-PROPORTIONAL-RANK.md`, 2556 bytes, sha256 `40c21dbf0f015a863f2f57d93f426e7105feb771b11a2e4b929ca822abe37310`. Both hashes agree. Line numbers are those of these files.

**My part.** Sections 0, 1, 2, 7, 9, 10, 11, the introductory paragraphs and the sheet text, line by line; Section 8 as second reader. I read the whole text twice, and at the end I compared this report with it once more. I did not look for reports on earlier checks of the text.

## 1. Result

**The part as a whole: VALID WITH MINOR FIXES.** I found no error and no gap in a statement or a proof. All findings concern credits, fairness of the description, wording and references. No theorem, proof or constant has to be changed.

| Item | Verdict |
|---|---|
| Section 0: conventions, (0.1) | VALID |
| Fact 1 = [LS], Lemma 0.1 | VALID, quoted correctly |
| Fact 2 = [NT], Theorem R | VALID, quoted correctly |
| Fact 3 = [D], Proposition 2.4 = [SR], Fact 0 | VALID, quoted correctly |
| Theorem 1: the statement, and its deduction from the claim in Section 8 | VALID |
| Comments (1), (2), (3), (4) | VALID |
| Comment (5) (Rado–Horn, Drury) | VALID (references missing, finding 6) |
| (R) ⇒ (H), and (H) ⇒ (R) | VALID |
| Corollary 1 | VALID |
| Corollary 2 | VALID (the sentence after it: finding 5) |
| Corollary 3 (a), (b) | VALID |
| Corollary 4, and the Remark after its proof | VALID |
| Lemma 2.1 (a), (b); Lemma 2.2; Lemma 2.3; Lemma 2.4 | VALID |
| Theorem 2 (both parts), and the Remark at the end of Section 2 | VALID |
| Lemma 7.1 | VALID |
| Section 8 (second reader) | VALID |
| Section 10 | VALID |
| Section 11 | VALID WITH MINOR FIXES (findings 1, 4, 6, 7) |
| Introductory paragraphs | VALID WITH MINOR FIXES (findings 2, 3) |
| Sheet text | VALID WITH MINOR FIXES (finding 10) |

Not my part, but read twice and re-derived: Lemma 3.1, Proposition 4.1, Lemmas 5.1 and 5.2 with the Appendix, Theorem E′. I have no objection.

## 2. Findings

None of them affects a theorem. Findings 1 and 2 are the ones that I consider necessary before publication.

**1. Credit for the scheme of the proof of Theorem 2** (Section 11, line 380: "I have not compared it with the proofs in the sources"). The author did not see the three texts with the original proofs, but did read [LLQR]. The proof of Theorem 3.5 there (which extends the theorem to $`p`$-stable variables; pp. 13–14 of arXiv:0902.2625v1) has the same scheme: a polynomial $`P`$ with $`\hat P\ge1/4\mathrm e`$ on $`A`$, $`\|P\|_1=1`$, $`\log_2\|P\|_\infty\le5\mathrm e\,q(A)`$; then $`[\![f]\!]\le4\mathrm e\,[\![f*P]\!]`$ "by the contraction principle"; then a bound for $`[\![f*P]\!]`$ by the theorem of Marcus and Pisier (Theorem 2.1 there) and an Orlicz norm of $`P`$, which is controlled by $`\log\|P\|_\infty`$. Part (b) in Section 2 of the note is this argument, with the entropy inequality (0.1) in place of the theorem of Marcus and Pisier. The note mentions only that the polynomial is quoted there. *Severity:* minor, but a question of credit. *Corrected text of the bullet:*

> The proof of Theorem 2 in Section 2 was first written, with a minimax argument in part (a), before I found these sources. The present part (a) was simplified after I had seen in [LLQR] that $`g`$ can be taken as a polynomial. The scheme of the proof (a polynomial $`g\ge0`$ with $`\int g\,dx=1`$, $`\hat g\ge c`$ on $`A`$ and $`\log\|g\|_\infty\le C\,q(A)`$; the contraction principle; a bound for the norm of the convolution of the random polynomial with $`g`$) is the one of the proof of Theorem 3.5 in [LLQR], pp. 13–14, which extends Theorem 3.4 to $`p`$-stable variables. There the last step uses the theorem of Marcus and Pisier and Orlicz norms; here it uses (0.1). I have not compared Section 2 with the proofs in the three texts which I did not see.

**2. The class of sets in Theorem 1** (introduction, line 5; sheet). By comment (5) a set in a torsion-free group satisfies (S) and (R) if and only if $`\Lambda\setminus\{0\}`$ is a finite union of linearly independent sets. These are classical Sidon sets. So in torsion-free groups the theorem gives no new Sidon sets; it says that among the sets with (R) only these have (S). This is said only in comment (5), to which the sixth item of Section 10 refers. A reader of the introduction or of the sheet could think that more is reached. *Severity:* minor (fairness). *Text to be added* in line 5, before "In a group of bounded exponent the condition always holds":

> In a torsion-free group a set satisfies both $`A(\Lambda)=B_0(\Lambda)`$ and the condition if and only if $`\Lambda\setminus\{0\}`$ is a finite union of linearly independent sets (comment (5) in Section 1). So the theorem gives no new Sidon sets there; it says that among the sets which satisfy the condition only these well-known examples have the property $`A(\Lambda)=B_0(\Lambda)`$.

(Optional, for arbitrary $`\Gamma`$: up to finitely many elements of $`\Lambda`$, (S) and (R) hold together if and only if $`|A|\le K_0h_N(A)`$ for all finite nonempty $`A`$. "Only if" is Section 8; "if" is Lemma 7.1.)

Apart from this the text says clearly what the theorem does not give: first line, "What stays open", and the first, fourth and fifth item of Section 10.

**3. "generates a large group"** (line 5). "The condition is that every finite quasi-independent subset $`Q`$ of $`\Lambda`$ generates a large group" is not the condition in groups with torsion: if $`\langle Q\rangle`$ is finite, always $`|\langle Q\rangle|\ge2^{|Q|}`$. What has to be large is $`\langle Q\rangle/N\langle Q\rangle`$, for one fixed $`N`$. For example, in $`\bigoplus_pℤ/p`$ (one summand for each prime) $`h_N\le\log N`$, and (R) holds for no infinite set. *Severity:* minor (imprecise summary). *Corrected text:*

> The condition is that there are $`N\ge2`$ and $`C`$ such that for every finite quasi-independent subset $`Q`$ of $`\Lambda`$ with $`n`$ elements the quotient of the group generated by $`Q`$ by the subgroup of its $`N`$-fold multiples has at least $`\mathrm e^{n/C}`$ elements; in a torsion-free group this means …

**4. [NT], Theorem 2** (line 371). "$`|A|\le C\,q(A)^2`$ for the finite subsets $`A`$ of a set with (S)" is false for $`A=\{0\}`$, where $`q(A)=0`$. *Corrected text:* "for the finite subsets $`A\not\ni0`$ of a set with (S)". *Severity:* trivial.

**5. The sentence after Corollary 2** (line 66): "For instance, if all $`R_e`$ are equal to $`\ell`$, then $`Q`$ consists of words of length at most $`\ell`$ …, and $`|E_Q|\le C\,h_N(Q)`$." As a consequence of (1.1) this is true. But it will be read as a description of the hypothesis, and then $`\log|W_Q|\le C\,h_N(Q)`$ and the factor $`1+\log\ell`$ are missing; the factor matters if $`\ell`$ depends on $`Q`$. *Severity:* minor. *Corrected text:*

> For instance, if $`\ell\ge1`$ is fixed and all $`R_e`$ are equal to $`\ell`$, then (1.1) says, up to the value of $`C`$, that $`Q`$ consists of words of length at most $`\ell`$ in the letters $`e\in E_Q`$, up to elements of $`W_Q`$, and that $`\log|W_Q|+|E_Q|\le C\,h_N(Q)`$.

**6. References for comment (5), and the classical form of the condition** (lines 58 and 382). The theorems of Rado–Horn and Drury are used without a reference: R. Rado, Quart. J. Math. Oxford 13 (1942), 83–89; A. Horn, J. London Math. Soc. 30 (1955), 494–496; S. W. Drury, C. R. Acad. Sci. Paris Sér. A 271 (1970), 162–163. (I checked the data with Crossref and zbMATH; I did not read these papers.) In the paragraph "What is new here" the classical form of the condition is not mentioned. I found no precedent for (R) in connection with (S); so the claim of novelty for Theorem 1 can stay. *Severity:* minor. *Text to be added* in comment (5): the three references; and in line 382, after the first sentence:

> For vector spaces over $`𝔽_p`$ conditions of the form $`|A|\le K\dim\langle A\rangle`$ for all finite $`A\subset\Lambda`$ are classical in the theory of Sidon sets (M.-P. Malliavin-Brameret and P. Malliavin 1967, with the theorem of Rado and Horn; see [NT], Section 11).

**7. Gaussian variables in [LLQR]** (line 91). "This changes the norms at most by constant factors" is true. But for Gaussian variables it is a theorem of Marcus and Pisier; [LLQR], p. 2, calls it "the non-trivial fact". (For signs it is elementary, and for Theorem 2 itself nothing non-trivial is needed.) *Text to be added:* "for Gaussian variables this is a theorem of Marcus and Pisier, see [LLQR], p. 2". At the same place: for the polynomial $`P`$ [LLQR] gives two sources, the thesis "or [10], p. 513", that is, the book of Li and Queffélec. *Corrected text:* "… is quoted from the same thesis (Lema 1.2) and from the book of Li and Queffélec (p. 513)". *Severity:* minor.

**8. Three small inconsistencies.** *Severity:* trivial.
* Comment (2), line 52: "not used here". But comment (5) uses that Sidon sets have (S). Write "used only in comment (5)".
* Comment (5), line 58: "they are used only in this comment". But line 359 in Section 10 uses comment (5). Write "only in this comment and in the remark on transference in Section 10".
* Plan of the proof, line 99: "The hypothesis is used for the first time here". Section 10, line 356, says correctly that (H) is used before, for $`h_N>0`$. Write "Apart from $`h_N(A)>0`$, the hypothesis is used here for the first time".

**9. Entropy** (line 11). The conventions $`0\log0=0`$, and $`D(\nu\|\mu)=+\infty`$ if $`\nu`$ is not absolutely continuous with respect to $`\mu`$, are used and not stated. *Severity:* trivial. *Text to be added:* "(with $`0\log0=0`$, and $`D(\nu\|\mu)=+\infty`$ if $`\nu`$ is not absolutely continuous with respect to $`\mu`$)".

**10. Sheet.** Minor points; see Section 6 below, with a corrected item.

**11. Notation** (optional). $`Q`$ is a quasi-independent set in Sections 1, 2, 9, and a number in Lemma 2.1(b), Proposition 4.1 and in "with $`Q=C_1D`$" in Section 8. $`D`$ is the entropy and the number $`h_N(A_0)`$. $`M`$ is a Gaussian vector and the constant $`4\Omega\log_2N`$. No proof is ambiguous, but another letter for the number $`Q`$ would help.

## 3. What was re-derived

**Quoted results.** The statements of the other notes could be taken as given. I re-derived those on which Theorem 1 rests nevertheless: [D], Section 2 (Proposition 2.4); [LS], Lemmas 0.1, 2.1, 2.2, 3.1, Theorem 3.2, Lemmas 4.1–4.3 and Section 5; [NT], Theorem R. I have no objection. So the proof of Theorem 1 is checked here down to textbook facts.

**Section 0.**
* Fact 1: [LS] states it for all polynomials with spectrum in $`\Lambda\setminus\Phi`$; this is the statement with $`N_\delta(F)`$, $`F`$ finite. If $`0\in\Lambda`$ and $`c<1`$, then necessarily $`0\in\Phi`$; this is consistent with the later use.
* Fact 2: same hypotheses and constant. $`0\notin A`$ is required in both texts and holds in Lemma 7.1. The hypothesis is needed for all $`c\inℂ^A`$, and Lemma 7.1 provides it for all $`c`$.
* Fact 3: the factor $`3\kappa^2/K_Z`$, the right side of (0.3), $`L_\delta`$, the variance $`\kappa^2/K_Z`$ of the real and of the imaginary part, and $`\frac14\kappa^2d_Z`$ are as in [D]. The proof uses only that the $`a_i`$ are nontrivial characters of a finite group whose dual has exponent dividing $`N`$, and $`K=|I|/d`$; so repetitions, and families which do not generate $`Z`$, are allowed. The maximiser is unique, since $`P_\delta`$ is convex and compact and the entropy is strictly convex.

**Section 1.**
* (1): for $`a\in A\setminus Q`$ a relation of $`Q\cup\{a\}`$ has a coefficient $`\pm1`$ at $`a`$ (also for $`a=0`$); so $`\langle Q\rangle=\langle A\rangle`$. (3): the subset sums are different. (4): take the least common multiple of the values of $`N`$; the omission of finitely many elements is harmless for (S) and for the Sidon property.
* (5): in $`\Gamma\otimesℚ`$ the condition of Rado and Horn is $`|A|\le k\,\mathrm{rank}\,\langle A\rangle`$ for all finite $`A`$, with $`k=\lceil K_0\log N\rceil`$; infinite sets by compactness of $`\{1,\dots,k\}^{\Lambda_0}`$; the finitely many other nonzero elements are added as sets with one element, which are independent because $`\Gamma`$ is torsion-free. Conversely $`|Q|\le\sum_j|Q\cap E_j|\le k\,\mathrm{rank}\,\langle Q\rangle`$, and Drury's theorem gives the Sidon property.
* (R) ⇒ (H): correct with $`C_1=C_2C`$. (H) ⇒ (R): the mean over $`\omega`$ is really needed. For fixed $`\omega`$ the integral over $`G`$ can contain other terms (for $`Q=\{1,2\}\subsetℤ`$ from the relation $`2\cdot1-2=0`$); these have mean $`0`$ over $`\omega`$, and the result is exactly $`\frac12|Q|`$, also for elements of order two.

**Section 2.**
* Lemma 2.1: (a) convexity and conditional expectation. (b) $`1+1.5576+1.4715+0.1465+\dots<4.18\le5`$.
* Lemma 2.2: an extension with the value $`z`$ at $`g_i`$ exists if and only if $`z^q=x_{i-1}(qg_i)`$; the choice is measurable; the conditional mean is $`\frac q\pi\sin\frac\pi q\ge\frac2\pi`$, with equality for $`q=2`$.
* Lemma 2.3: correct, and sharp in the limit (elements of order two, $`g=\prod(1+ta)`$, $`t\to0`$).
* Lemma 2.4: a relation $`m`$ contributes $`2^{-|m|}`$, also for repeated elements, for elements of order two and for $`\chi_i=-\chi_j`$. $`\theta s\ge150/\mathrm e^2>20.3`$; Chebyshev $`4/(\theta s)<0.198`$; Markov $`\mathrm e^{-2}<0.136`$; so a good $`I`$ exists. $`m+m'`$ has coefficients in $`\{-1,0,1\}`$, because the supports are disjoint. $`E+1\le E+n`$ uses $`n\ge1`$. $`\frac1{4\mathrm e^2}-\frac2{300}=0.0271\ldots\ge\frac1{60}`$.
* Theorem 2: repeated choices are harmless, since the elements of a quasi-independent subfamily are different. $`R_j`$ has nonnegative coefficients and constant term at least $`1`$. $`t_a=1/(60\hat g(a))\le1`$. The symmetry of $`g`$ gives $`\tilde Y(x)=\int Y(x+y)g(y)\,dy`$. Four directions cost $`\sqrt2`$ and $`\log4`$. $`300\log2+\log4<209.4\le210`$; $`60^2\cdot2\cdot210=1\,512\,000\le2\cdot10^6`$.
* Remark: correct in both directions.

**Section 7.** $`E\cap A_s`$ generates $`\langle A_s\rangle`$; the two partial summations are correct; $`\alpha\le\frac2{\pi\log2}<0.919`$, as Fact 2 requires.

**Section 8.** (H) follows from (R) with a constant that depends only on $`C`$. $`M,J,\eta,\kappa,c_\ast`$ depend only on $`N,C_1`$; then come $`\delta,\Phi`$; then $`\varepsilon_1,\rho_\ast,c`$; then $`L`$; then $`K_\ast(\Lambda,L)`$; then $`K_0`$. Nothing is used before it is chosen, and nothing depends on $`A`$. Checked in detail: $`h_N(B)\ge1/C_1`$; $`\frac{\pi^2}4C_1D<\frac{10}4C_1D<\frac{JD}{4\log N}`$; (8.3), (8.4); $`N_\delta(A')\ge2c_\ast`$; $`s'\le s_\ast/2`$; $`K'>4>2s_\ast`$; $`𝔼|C_{s_\ast}|\ge\rho_\ast|A'|`$; $`X`$ has $`m`$ elements and is quasi-independent modulo $`V'`$; the contradiction with (8.2). Claim ⇒ Theorem 1: Lemma 7.1 for $`\Lambda_0\not\ni0`$, then finitely many elements. The case $`\Lambda_0=\emptyset`$ is trivial.

**Section 9.**
* Corollary 1: correct; for torsion-free $`\Gamma`$ even $`|Q_j|/\mathrm{rank}\,\langle Q_j\rangle>j\log2`$.
* Corollary 2: $`W_Q`$ need not be contained in $`\langle Q\rangle`$, and the letters need not be independent; only the partition of $`G`$ by $`u|_{W_Q}`$ and by the arcs is used. $`\lceil x\rceil\le2x`$ for $`x\ge1`$, $`\log8\pi=3.22\ldots\le4`$, factor $`32`$. $`E_Q=\emptyset`$ is allowed.
* Corollary 3: (a) $`1/\log2\le2`$. (b) $`W/\langle Q_1\rangle`$ is finitely generated and equal to $`N`$ times itself, so it is finite of order prime to $`N`$. The hypothesis on the prime factors of the orders is used exactly once, and it is needed for this step: for other orders the step fails in examples. $`W_Q`$ is a quotient of $`W/NW`$. $`C=1+2\ell(1+\log\ell)`$. The containment in [TF], Theorem 2(c) and Corollary 1, is as stated.
* Corollary 4: $`\mathrm{Hom}(W,ℝ)\to\hat W`$ is onto, since $`W`$ is free; it is injective on $`tQ^\circ`$, since $`2t<1`$; $`|P|=t^r\,\mathrm{vol}(Q^\circ)`$; $`|Q|\le8r\log(4\pi C)`$. Remark: correct.

**Section 10.** All statements checked, those on [TF], Corollaries 3, 4 and 5, against that text. In the third item $`C'=C_1/\eta`$ is correct. The constants depend, as stated, on Fact 1 for finitely many values of $`c`$: $`c_\ast`$ of Section 8, $`1/(20\sqrt L)`$, and $`\frac1{33}`$ from [LS], Lemma 4.3.

**Section 6, compared with Section 5 of [LS].** The condition on $`d`$, $`K`$, the bound $`\frac1{16}|X|`$ for the bad pairs and $`|X'|\ge\frac{15}{16}|X|`$ are correct. Neither (5.2) nor the second half of (5.3) of [LS] is used for (6.2); so (6.2) holds for every $`\varepsilon`$, as the note says. $`\frac1{20}\sqrt{16/15}=0.0516\ldots<\frac1{16}`$.

## 4. Second derivations

**Lemma 2.4, by counting.** Let $`R`$ be the set of the relations of $`(\chi_1,\dots,\chi_s)`$, and suppose that quasi-independent subfamilies have at most $`n`$ elements. Then for all integers $`k\ge1`$ with $`n\le k\le s/2`$
```math
\int_G\prod_{i=1}^s(1+\mathrm{Re}\,\chi_i)\,dx\ \ge\ \Bigl(\frac s{2k}\Bigr)^{k-n}.\qquad(*)
```

*Proof.* Let $`S\subset\{1,\dots,s\}`$, $`|S|=k`$, and let $`m_S`$ be a relation of maximal length with support in $`S`$ ($`m_S=0`$ is admitted). $`S\setminus\,\mathrm{supp}\,m_S`$ is quasi-independent, because a relation $`m'\ne0`$ supported there would give the longer relation $`m_S+m'`$. So $`|m_S|\ge k-n`$. A relation of length $`l\le k`$ has its support in $`\binom{s-l}{k-l}`$ of the sets $`S`$, and $`\binom{s-l}{k-l}/\binom sk=\prod_{i<l}\frac{k-i}{s-i}\le(k/s)^l`$. Counting the sets $`S`$ we get
```math
1\le\sum_{m\in R,\,|m|\ge k-n}\Bigl(\frac ks\Bigr)^{|m|}=\sum_{m\in R,\,|m|\ge k-n}\Bigl(\frac{2k}s\Bigr)^{|m|}2^{-|m|}\le\Bigl(\frac{2k}s\Bigr)^{k-n}\sum_{m\in R}2^{-|m|},
```
and the last sum is the integral. $`\square`$

For $`s\ge300n`$ and $`k=\lfloor s/(2\mathrm e)\rfloor`$ the right side of $`(*)`$ is at least $`\mathrm e^{k-n}\ge\exp(s/(2\mathrm e)-2n)\ge\mathrm e^{s/6}`$. This is stronger than Lemma 2.4, and the inequalities of Markov and Chebyshev are not needed. (It is only a check; the text need not be changed.)

**The inequality of Theorem 2, without Lemma 2.4.** Let $`A\subset\Gamma\setminus\{0\}`$ be finite and nonempty, $`n=q(A)`$. By [NT], Lemma 7 (a), (b), there are an absolute constant $`C_0\ge1`$ and a symmetric open set $`U`$ with $`|U|\ge\mathrm e^{-C_0n}`$ such that the density $`\kappa=1_U/|U|`$ satisfies $`\hat\kappa\ge\frac12`$ on a set $`A_1\subset A`$ with $`|A\setminus A_1|\le\frac1{16}|A|`$. Part (b) of the proof of Theorem 2, with $`\kappa`$, $`A_1`$, $`\frac12`$ in place of $`g`$, $`A`$, $`\frac1{60}`$, gives $`[\![A_1]\!]\le2\sqrt2\,((C_0+2)\,n\,|A|)^{1/2}`$. Apply the same to $`A\setminus A_1`$, and so on; the numbers of elements decrease at least by the factor $`16`$. By the triangle inequality
```math
[\![A]\!]\le2\sqrt2\sum_{j\ge0}4^{-j}\,((C_0+2)\,n\,|A|)^{1/2}\le4\,((C_0+2)\,n\,|A|)^{1/2}.\qquad\square
```
So (R) ⇒ (H), and with it Theorem 1, is confirmed without Lemma 2.4. The proof of [NT], Lemma 7, which I also checked, goes through entropy and combinatorial dimension. It is not completely independent: a longest relation in a random subset is removed there, too ([NT], Lemma 4, part (d) of the proof). The sentence in Section 11 of the note that [NT] does not contain the inequality of Theorem 2 is correct; but the inequality follows from Lemma 7 there in these few lines.

## 5. Tests with a program

Numerical evidence is not proof. The programs are in the folder `checks/quasi-independent-subsets-1/`; their outputs are not published.

* *Lemma 2.4, small families, exact arithmetic.* 2250 random families with $`s\le14`$ (repetitions and $`0`$ allowed) in $`ℤ`$, $`ℤ^2`$, $`ℤ/12`$, $`𝔽_2^3`$, $`𝔽_2^5`$, $`𝔽_3^2`$, $`𝔽_3^3`$, $`ℤ/4\timesℤ/6\timesℤ`$: the counting inequality and $`(*)`$ hold in all cases.
* *Lemma 2.4 with $`s=300\,q(A)`$.* Exact integers for $`\{1,\dots,M\}`$, $`M=1,2,3,4,6,7`$, and $`\{3,5,6,7\}`$ in $`ℤ`$, with uniform and random multiplicities; floating point for all nonzero elements of $`𝔽_2^3,𝔽_2^4,𝔽_2^6,𝔽_3^2,𝔽_3^3,ℤ/12,ℤ/4\timesℤ/6`$. The logarithm of the integral is between $`0.98\,s\log2`$ and $`s\log2`$ in all cases, far above $`s/60`$. Example: $`\{1,\dots,7\}`$, $`q=4`$, $`s=1200`$: $`826.2`$ against $`20`$.
* *Theorem 2.* $`\{1,\dots,M\}`$ with $`M\le161`$; $`\{1,\dots,l\}`$ times a dissociate set; sums and differences of two letters; all nonzero elements of $`𝔽_2^4,𝔽_2^8,𝔽_3^3,𝔽_3^5,ℤ/4\timesℤ/6,ℤ/60`$; random sets in $`𝔽_2^9`$. The greedy construction stops after at most $`q(A)`$ steps (allowed: $`300\,q(A)`$), $`\hat g\ge\frac1{60}`$ on $`A`$, and $`[\![A]\!]^2/(|A|q(A))`$ is between $`0.70`$ and $`1.26`$ (allowed: $`2\cdot10^6`$). Here $`[\![A]\!]`$ is the mean over 300 random samples, not an exact value; for sets of integers the maximum is taken over a grid of at least $`16\max A`$ points.
* *Other statements.* Lemma 2.2 (basis of $`𝔽_2^k`$, random samples: quotient $`0.746`$ at $`k=12`$; the limit is $`\frac2\pi=0.637`$); Lemma 2.3 (no violation; quotient $`0.998`$ for elements of order two); $`[\![Q]\!]\ge\frac12|Q|`$ and the exact mean $`\frac12|Q|`$; (3.2) and comments (1), (4) (Smith normal form, 2000 cases); the inequality in Lemma 7.1; the step on the components in Corollary 3(b) (1462 sets; without the hypothesis on the orders it fails for 208 of them); Corollaries 2 and 4 in rank at most $`2`$. No contradiction.

## 6. The sheet text

Every mathematical sentence is correct and agrees with the theorems. (In Theorem 1 the sheet admits $`Q=\emptyset`$; this is harmless.) "Quasi-independent" and "(S)" are used as in the published sheet (`problem.tex` of p034 in the repository, commit `3645e7de`); the label `i:rank` is new there. Minor points:

1. In both versions $`C_2`$ is not explained; write "with an absolute constant $`C_2`$". In the Markdown version the $`\omega_a`$ are not explained either: "$`\omega_a`$ independent and uniformly distributed on the unit circle".
2. "$`N\ge2`$" → "an integer $`N\ge2`$".
3. The sentence of finding 2 should be added, and that the proof rests on the notes on bounded exponent and on layered sets.
4. The first line of the item is 43 pt too long (the long file name). `\sloppy` inside the item removes this.
5. The new item makes three places of the published sheet incomplete.
   * End of the first paragraph of "Our progress": "For the question itself we have, in the other groups, necessary conditions and an exact reformulation in terms of finite sets." → "… necessary conditions, the answer yes for the sets in (`\ref{i:rank}`), and an exact reformulation in terms of finite sets."
   * "What stays open": after "in particular for $`\Gamma=ℤ`$" add "where (`\ref{i:rank}`) says nothing"; and "the bounds in the proofs of (`\ref{i:main}`) and (`\ref{i:rank}`) depend on $`N`$".
   * "Texts and audits": add the new note and its reports.

   If the item is placed between `i:layered` and `i:finite`, the sentence "We did not find (`\ref{i:main}`) to (`\ref{i:finite}`) in the sources that we could read" covers Theorem 1, as it should; Theorem 2 is marked as known in the item itself.

Corrected item (it compiles in the published sheet without an overfull line):

```latex
\item\label{i:rank} {\sloppy \emph{Quasi-independent subsets of proportional rank} (\texttt{NOTE-}\allowbreak\texttt{QUASI-}\allowbreak\texttt{INDEPENDENT-}\allowbreak\texttt{SUBSETS-}\allowbreak\texttt{OF-}\allowbreak\texttt{PROPORTIONAL-}\allowbreak\texttt{RANK.md}, Theorem~1 and Corollary~1). Let \(\Lambda\) have (S), and suppose that there are an integer \(N\ge2\) and a number \(C\) with \(|Q|\le C\log|\langle Q\rangle/N\langle Q\rangle|\) for all finite quasi-independent \(Q\subset\Lambda\) (for torsion-free \(\Gamma\) this means \(|Q|\le C'\operatorname{rank}\langle Q\rangle\) with some \(C'\)). Then \(\Lambda\) is a Sidon set. So a set with (S) in a torsion-free group that is not a Sidon set contains finite quasi-independent sets \(Q_j\) with \(|Q_j|/\operatorname{rank}\langle Q_j\rangle\to\infty\). For \(\Gamma=\Z\) this says nothing: there every rank is at most \(1\), and no infinite \(\Lambda\) satisfies the condition. In a torsion-free group the sets which satisfy both the condition and (S) are the sets \(\Lambda\) for which \(\Lambda\setminus\{0\}\) is a finite union of linearly independent sets. (The proof uses the results of the notes for {\rm(\ref{i:main})} and {\rm(\ref{i:layered})}, and a known theorem of L.~Rodr\'{\i}guez-Piazza, 1987, for which the note gives a short proof, Theorem~2: the mean of \(\|\sum_{a\in A}\omega_aa\|_\infty\) over independent \(\omega_a\), uniformly distributed on the unit circle, is at most \((C_2|A|q(A))^{1/2}\) with an absolute constant \(C_2\), for all finite nonempty \(A\subset\Gamma\setminus\{0\}\), where \(q(A)\) is the largest size of a quasi-independent subset of \(A\).)\par}
```

## 7. Comparison with the literature

* **[LLQR], arXiv:0902.2625v1** (16 February 2009). P. 10: Theorem 3.3 (Pisier), $`[\![A]\!]_2\ge c|A|`$ for all finite $`A\subset\Lambda`$; Theorem 3.4 (Rodríguez-Piazza [20]; [21], Teorema IV.1.3), $`K^{-1}q(A)\le\|i_{A,2}\|^2\le Kq(A)`$ (3.2) and $`q(A)\ge K^{-1}[\![A]\!]_2^2/|A|`$ (3.3). P. 11: "see also [10], Chapitre 12, Exercice 12.1". P. 13: the polynomial $`P`$. The quotations in the note are correct. The paper does not exclude $`A=\{0\}`$ in (3.3), where the inequality fails; the note has the correct hypothesis.
* **arXiv:0912.4214v1** (21 December 2009). P. 8, Proposition 1.6; p. 24, the remark after the proof of Theorem 2.7: $`|B|\ge\delta(|A|/\psi_A)^2`$ from [52], Lema 2.4, "actually implicitly already contained in [48]" (Pisier 1981). Quoted correctly, with the necessary addition $`A\ne\emptyset`$, $`0\notin A`$.
* **[B], Bourgain 1985** (Ann. Inst. Fourier 35, no. 1, 137–148, read at Numdam). Pp. 138–139: the theorem of Section 2, (1) ⇔ (3), and that (2) ⇒ (1) and (1) ⇒ (3) are due to Pisier. Pp. 139–140: Lemma 1, a relation of maximal length is removed. Quoted correctly; the note adds the necessary condition $`0\notin\Lambda`$.
* The bibliographic data in Section 11 agree with Crossref and zbMATH.
* **Search** (arXiv, zbMATH Open, web) for conditions $`|Q|\le C\,\mathrm{rank}\,\langle Q\rangle`$ or $`q(A)\le C\,\mathrm{rank}\,\langle A\rangle`$ in connection with (S), Sidon sets, Riesz products and Pisier's criterion: no precedent for (R) or Theorem 1, and no solution of the question of Pigno and Saeki. Related: the classical criterion over $`𝔽_p`$ (finding 6), and M. Lewko, arXiv:2606.06669v1 (4 June 2026), who proves that for $`\Gamma`$ of bounded exponent a set without $`0`$ is a Sidon set if and only if it is a finite union of quasi-independent sets. He uses $`|\langle A\rangle|\ge2^{\delta|A|}`$ and the theorem of Rado and Horn; there is nothing on (S) in his paper.
* **Not seen:** Pisier's papers of 1981 and 1983 (the server refused the download of the second one, and I did not try to get around this; a search engine shows its abstract and its Theorem 2, which agree with the attribution in the note); the note of 1987 and the thesis of Rodríguez-Piazza; the book of Li and Queffélec; the papers of Rado, Horn, Drury, and Malliavin-Brameret and Malliavin. The attributions to them are second-hand. The note says the same of its own sources.

## 8. Limits of this audit

The second derivations were written with knowledge of the text; this is not a blind reconstruction. [TF] was only compared with the places where it is quoted; its proofs were not checked (they are not used). The remark in Section 11 on unpublished working notes of the author of [D], and the paragraph "Checks", cannot be verified from the files that I have.
