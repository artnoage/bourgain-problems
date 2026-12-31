*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in finding or writing the proof. No human has checked it. The object is the text in which the proof of Theorem Q was submitted to the audit (sha256 c167f1fda82697a31d43829b236b277de4f64b7bf6d9b515266cd23fb7e4a044), not the published note `NOTE-QUESTION-Q.md`; for the differences see the head of that note. The verdict is VALID for Theorem Q, for every step of its proof and for the consequences, and VALID WITH MINOR FIXES for the whole text: no error and no gap in the proof. F1, F4 to F7 and F10 are carried out in the published note. For F2, F3 and F9 the note, which was written during the audit, contained the reference, the two proofs and the definitions already; so its Section 3, the second construction, stays. The number in F8 does not occur in it any more. The changes in the two other notes (Section 9) are carried out, too. Section 5 contains a second proof of Steps 3 to 5 with covering numbers, written with knowledge of the text. The programs and their outputs are in `checks/question-q-2/`. sha256 of the original report: 2ae7a013d934cdd5ef2678ee9abb69300b81a206c07091a1e1883f3f1bbc3bf7.*

# Audit of the proof of Theorem Q (second report)

31 December 2026. Written by an AI agent. No human has checked this report.

**Text:** "Question Q has a positive answer" (13924 bytes, sha256 `c167f1fd…`). Background: [SF] = `NOTE-SUMSETS-AND-THE-FIRST-PART.md` (47667 bytes, `8f7defb9…`), [W] = `NOTE-WHERE-THE-METHOD-STOPS-FOR-Z.md` (45134 bytes, `6a53ba3d…`), both in the audited versions, and programs of the author.

**My part:** attempts to break the proof; constants and convergence; a second proof of a critical step; the literature; the texts for the changes in [SF] and [W]. The complete re-derivation is the part of the first report. I read the whole proof line by line all the same (three times), because the attempts to break it make no sense otherwise. I did not see the first report or any other report on this text.

## 1. Verdicts

| Statement | Verdict |
|---|---|
| Lemma B1, with (B.2) and (B.3) | VALID |
| Step 2: (i), (ii), (iii), (B.4); (B.5)–(B.8) | VALID |
| Step 3: (B.9), the formula for the entropy, convergence | VALID |
| Step 4: the two standard facts, (R1), (R2) | VALID |
| Step 5, (B.1), **Theorem Q**, and $`\lvert q(T)T_0\rvert\le e^{97q(T)}`$ | VALID |
| Consequences 1 and 2 | VALID |
| Consequence 3 | VALID (its last sentence should be more exact, finding F4) |
| Consequences 4 and 5 | VALID |
| Section "A second construction of $`\rho`$ for torsion-free groups" | VALID WITH MINOR FIXES (F3) |
| Section "Numerical checks" | VALID WITH MINOR FIXES (F1, F8) |
| **My part as a whole** | **VALID WITH MINOR FIXES** |

**The proof of Theorem Q is right. I found no error and no gap in it, and no attempt to break it had success.** Section 5 contains a second proof of Steps 3 to 5 with covering numbers, without entropy; it gives Theorem Q again (with $`e^{213q}`$ in place of $`e^{97q}`$). All fixes concern things around the proof: a reference, missing test files, one section which is not needed, and sentences which must be brought up to date before the publication. None of them changes a statement or a step of the proof.

## 2. Findings

**F1 (Status; "Numerical checks"; minor).** (a) The program `t11_exact_identity.py` is mentioned twice, but it was not among the programs that I received. (b) `t10_recursion_gaussian.py` stops with an error, because it imports `q_of` from a module `t9_q` which was not among them either. With the functions `red`, `qi`, `q_of` of `t9_gaussian_greedy.py` in a file `t9_q.py` it runs and prints the numbers of the text (56 cases, 0.01363, 0.11182). *Correction:* add both files, or delete the mention of `t11`. My `s5_exact.py` tests the same two statements exactly and can replace `t11`. (Added for the publication: both missing files are now in `checks/question-q/`, with the other programs of the author.)

**F2 (remark after Lemma B1; minor).** The source is quoted from memory. I have read it. *Corrected text:*

> (For Gaussian sums over lattices (B.2) is Theorem 2.1, and formula (4a) in Corollary 2.2, of O. Regev and N. Stephens-Davidowitz, *An inequality for Gaussians on lattices*, SIAM J. Discrete Math. 31 (2017), no. 2, 749–757, arXiv:1502.04796v3, with essentially the same proof. The proof is included here, because it is short.)

**F3 (second construction; minor).** The section is right, but it is the only place which rests on a theorem that is quoted without reference and without its hypotheses (Ginibre's inequality), and the bound for $`h`$ is only asserted. The section is not needed for anything. *Recommendation:* leave it out. If it stays, add the two short proofs in Section 6 below.

**F4 (Consequence 3, last sentence; minor).** "statement (II) alone would now be enough" is right for the statement (II) restricted to the finite subsets of the given group. (II) in [W] is stated for all compact abelian groups at once. *Corrected text:*

> The deduction in [W] after (II) uses (I) and (II), for a given group $`\Gamma`$, only for finite subsets of $`\Gamma`$. So for torsion-free $`\Gamma`$, in particular for $`ℤ`$, it would now be enough to prove (II) for the finite subsets of torsion-free groups. This is not done.

**F5 (head of the text; must be changed before the publication; editorial).** The heading (it calls the text a part of another report), "Nobody else has checked it. It needs an independent audit before anything is built on it" and "I made no search of the literature" are no longer true after the audits. *Corrected text* (the first paragraph only if the first audit has a positive result, too):

> **Status.** Found on 31 December 2026 during the audit of [SF] and [W]. Two auditors have checked it independently of each other; their reports are published with this note. The single steps were tested by programs; this is no part of the proof.
>
> **Literature.** In additive combinatorics quasi-independent sets are usually called *dissociated*, and $`q(T)`$ is called the *additive dimension* $`\dim(T)`$; see for example T. Schoen and I. D. Shkredov, *Additive dimension and a theorem of Sanders*, J. Aust. Math. Soc. 100 (2016), no. 1, 124–144, arXiv:1404.2044v1. The bound $`|nT_0|\le(2n+1)^{\dim(T)}`$ is standard; for $`n=\dim(T)`$ it has the logarithmic loss which Theorem Q removes. The growth of $`|nA|`$ in terms of $`\dim(A)`$ is the subject of I. D. Shkredov, *Additive dimension and the growth of sets*, Discrete Math. 347 (2024), no. 9, 114077, arXiv:2205.07296v1; Theorem 1 there gives lower bounds, Proposition 26 with formula (59) an upper bound with the logarithm. In a search of arXiv, Crossref, OpenAlex and zbMATH Open on 31 December 2026 no statement like Theorem Q was found. This does not prove that it is new.

**F6 (Step 2 (iii); very minor).** "This is false for $`u\ge20`$" is right, but only $`u=20`$ can be seen by inserting the number. *Corrected text:* "This is false for $`u=20`$ ($`4.10>3.996`$), and the difference $`0.205\,u-1-\log u`$ is increasing for $`u\ge5`$; so it is false for all $`u\ge20`$."

**F7 (paragraph "Idea"; very minor).** "the costs form convergent series; so no factor $`\log q`$ appears" does not say why. The first kind of costs is not small because of a convergent series, but because all scales use the same function $`L`$. *Corrected text:* see Section 4.

**F8 ("Numerical checks", second item; very minor).** The smallest quotient which the program `t9_gaussian_greedy.py` prints is $`0.99999999976750\ldots=1-2.3\cdot10^{-10}`$, not $`1-2.4\cdot10^{-10}`$.

**F9 (beginning; editorial).** The new note will be read without [SF]. Add the definition of quasi-independence and the statement which is used in Step 2 (ii):

> A finite set $`Q`$ is *quasi-independent* if $`\sum_{b\in Q}n_bb=0`$ with $`n_b\in\{-1,0,1\}`$ holds only for $`n=0`$. *Fact 1* ([SF], Section 2; [W], Lemma 1; it follows from the lemma of Sauer and Shelah): if $`y_1,\dots,y_m\in T`$, not necessarily different, then the sums $`\sum_{i\in I}y_i`$, $`I\subset\{1,\dots,m\}`$, take at most $`\sum_{j=0}^{q(T)}\binom mj`$ values.

(I checked Fact 1 and its proof in [SF] for sequences with repetitions and for groups with torsion: right.)

**F10 (optional).** (a) Add the second proof of Section 5: it is short, needs no entropy, and lets a reader check the theorem in two ways. (b) One could add that by Proposition C (a) of [SF] Theorem Q gives $`|uq(T)\,T_0|\le e^{97q(T)(2+\log_2u)}`$ for all integers $`u\ge1`$; for large $`u`$ this is better than (B.1). (c) By the example in [SF], after Proposition E, the constant in $`|q(T)T_0|\le C_0^{q(T)}`$ is at least $`((1+\sqrt5)/2)^5=11.09\ldots`$

## 3. Attempts to break Theorem Q

*By theory.* In each case $`|qT_0|`$ or a lower bound for it is known without Theorem Q.

* **$`T_n=\{-1,0,1\}^n`$.** Here $`|mT_n|=(2m+1)^n`$. So Theorem Q says $`q(T_n)\ge\frac n{97}\log(2q(T_n)+1)`$, that is $`q(T_n)\ge cn\log n`$. This is true, and the order is known: by Theorem 1 of V. F. Lev and R. Yuster (Electron. J. Combin. 18(1) (2011), arXiv:1005.0155v1) $`\{0,1\}^n`$ has a dissociated subset with $`(1+o(1))\,n\log_2n/\log_29`$ elements. So $`\log|qT_n|/q\le(1+o(1))\log9\approx2.2`$. This family is the reason why Theorem Q is not trivial: a proof which used only the rank $`n`$ would fail here, and the theorem would be false if $`q(T_n)`$ were of the order $`n`$.
* **Hadamard rows,** $`T=\{e_1,\dots,e_n,v_1,\dots,v_n\}\subsetℤ^n`$: $`n\le q\le|T|=2n`$, so $`|qT_0|\le C^n`$ by counting the coefficients. The convex hull is large: $`\mathrm{vol}(\mathrm{conv}\,T_0)\ge2^nn^{n/2}/n!`$. There is no contradiction, because $`qT_0`$ is then only a small part of the lattice points of $`q\,\mathrm{conv}(T_0)`$. Already for $`n=4`$, $`q=7`$: $`|7T_0|=21785`$, and $`7\,\mathrm{conv}(T_0)`$ contains 31585 lattice points.
* **Convex hulls in general.** What is true for all finite $`T\subsetℤ^n`$ which span $`ℝ^n`$ and all $`m\ge n`$ is $`|mT_0|\ge(m/n)^n`$, because $`m\,\mathrm{conv}(T_0)\subset mT_0+n\,\mathrm{conv}(T_0)`$ by the lemma of Shapley and Folkman. For $`m=q`$ this is at most $`e^{q/e}`$. The stronger inequality $`|mT_0|\ge c^nm^n\,\mathrm{vol}(\mathrm{conv}\,T_0)`$ is false for $`m=q`$ in general (Hadamard rows); if $`T`$ generates $`ℤ^n`$, it holds for large $`m`$. For large $`m`$ (B.1) says something true but weak: a symmetric convex body of volume $`v`$ contains at least $`2^{-n}v`$ lattice points; so $`mT_0`$ can contain a proportion $`e^{-n}`$ of the lattice points of $`m\,\mathrm{conv}(T_0)`$ only if $`n\log m+\log\mathrm{vol}(\mathrm{conv}\,T_0)\le C(q+m)`$. For Hadamard rows and $`m\ge C\sqrt n`$ this means $`m\ge cn\log n`$, while a direct count of the sums gives the stronger condition $`m\ge cn^{3/2}`$.
* **Roots $`e_i-e_j`$, $`0\le i<j\le n`$:** $`q=n`$ and $`|nT_0|=\sum_k\binom nk^2\binom{n+k}k=3,19,147,1251,11253,\dots`$, growth $`((1+\sqrt5)/2)^{5n}`$ (as in [SF]). This is the largest quotient which I found: $`\log|qT_0|/q\to2.406`$.
* **Dyadic sets, intervals, all of $`ℤ/p`$, $`𝔽_2^n`$, $`𝔽_3^n`$, finite groups:** $`\log|qT_0|/q`$ is at most $`\log3`$ for $`T=\Gamma`$, because $`\Gamma`$ is contained in the set of the sums $`\sum_{b\in Q}n_bb`$; it tends to $`\log2`$ for dyadic sets.
* **Lower bounds from the literature:** $`|nA|\ge(\dim(A)/4n)^{n-1}`$ for $`C^{-1}\log|A|\le n\le\dim(A)/4`$ (Shkredov, arXiv:2205.07296v1, (3)). At $`n=\varepsilon q`$, $`\varepsilon<\frac14`$ fixed, this is $`e^{c(\varepsilon)q}`$ when the condition on $`n`$ is satisfied. So it is compatible with Theorem Q.

*By programs* (evidence, not proof; Section 10): 21 sets of these types with the construction of Step 2 and all inequalities; 14 sets with the exact suprema $`I_m(\beta)`$ (channel capacities); an exact table of $`|qT_0|`$; and a local search for sets $`T\subset\{-1,0,1\}^n`$, $`n\le4`$, with a large quotient $`\log|qT_0|/q`$. The largest value of the search was 1.77.

*Weak points at which I looked especially.* (1) Elements of order 2 in $`\Gamma`$: they do no harm, since $`\ker\pi\subsetℤ^m`$ is torsion-free, and (B.3) lives on $`ℤ^m`$. (2) $`\rho\le1`$ is used in Step 2 (i) for all $`|k|\ge2`$; it is proved before, for every $`Y`$. (3) Repetitions in $`Y`$ are necessary and are allowed in Fact 1. (4) $`m<q`$ in Step 2 (iii): then $`B(m)=2^m`$, and the bound for $`a`$ holds, too. (5) $`E=\infty`$ outside $`\Gamma_1`$: all random elements stay in $`\Gamma_1`$, and all relative entropies are finite, since they are at most $`\beta\,𝔼\,E(x-2Y)`$ or the corresponding finite expression in (R2). (6) (B.9) needs $`\beta/2\ge1`$; it is used at $`\beta_{k+1}\ge3`$, $`4\beta_k\ge8`$ and at $`\beta=2`$. (7) In (R1) the coins are independent of $`x`$, while $`x'`$ depends on $`x`$; $`V'`$ is independent of $`(x,x')`$, so $`x\to x'\to Y`$ is a Markov chain, and $`V`$ is independent of $`(x,Y)`$. (8) The sign in (R2): $`-\beta_1\langle E\rangle_{\beta_1}+\beta_2\langle E\rangle_{\beta_1}\le0`$ needs $`\beta_2<\beta_1`$; here $`\beta_1/\beta_2=8/3`$.

## 4. The two recursions: constants, and where $`\log q`$ disappears

**Constants.** No constant depends on $`q`$, on $`m`$, on $`\beta`$ or on the group. In (R1) there are the numbers $`4`$ (from $`E(2\chi)\le4E(\chi)`$) and $`2\log2`$ (from $`E\le\log2`$ on $`T_0`$ and (B.6)); (R2) contains no constant. The set $`T`$ enters both only through the function $`L`$, which is nonincreasing on $`[1,\infty)`$ with values in $`[0,a]`$. The number $`q`$ enters once, in Step 2, by $`a\le5.25q`$. I recomputed: $`\theta=2.128937`$, $`\log(\theta/2)=0.062476`$, $`\log\frac2{\theta-1/2}=0.205220`$; $`20\log\frac\theta2+\log(20e)=5.2452`$; $`\sum_k\beta_km_k\le8M`$; the lengths of the intervals in units of $`\log\frac32`$ are $`2.419`$, $`1.710`$, $`1.710`$, so the overlaps are at most $`3,2,2`$; the sum is $`3a+4a+4a+(a+\log2)+2a=14a+\log2`$; and $`14\cdot5.25+\log2+32\log2<96.38<97`$. All right.

**Where the loss disappears.** A text for the paragraph "Idea" (F7), which a reader can check:

> There are $`\log_2M`$ halvings, and at the halving number $`k`$ one pays differences of values of *one* monotone function $`L`$, with values in $`[0,a]`$, between points which are comparable with $`\beta_k=2(\frac32)^k`$, and in addition $`2(\log2)\beta_km_k`$. Since $`\beta_k`$ grows geometrically, every point lies in at most $`3`$, $`2`$ and $`2`$ of the three kinds of intervals; so the differences of all scales together cost at most $`3a+4a+4a=11a`$, and not a multiple of $`a\log M`$. Since random signs give $`𝔼\,E(w)\le2(\log2)m`$ (and not $`m^2`$) and $`\beta_k`$ grows more slowly than $`m_k=M2^{-k}`$ decreases, the other costs form a geometric series.

*A test of this explanation.* With $`\beta_k=2g^k`$ in place of $`2(\frac32)^k`$ the proof works for each fixed $`g`$ with $`1<g<2`$: the last sum is $`4M/(2-g)`$, and the overlaps are bounded by constants which depend on $`g`$. For $`g=1`$ every scale pays $`L(2)-L(8)`$ again, and for $`g=2`$ every scale pays $`2M`$ again: in both cases the factor $`\log M`$ comes back. The room between $`1`$ and $`2`$ comes from the fact that $`E`$ grows by a factor of at most $`4`$ under doubling, while $`E`$ of a random sum grows only linearly.

The usual argument writes all elements of $`mT_0`$ with one maximal quasi-independent set $`Q`$ and with coefficients up to $`m`$; it pays $`\log(2m+1)`$ for each of the $`q`$ elements of $`Q`$.

## 5. A second proof of Steps 3 to 5, with covering numbers

It uses only the following properties of $`E:\Gamma\to[0,\infty]`$, all from Steps 1 and 2: $`E(0)=0`$, $`E(-\chi)=E(\chi)`$, (B.5), hence (B.6), $`E\le\log2`$ on $`T_0`$, and $`\sum_\chi e^{-E(\chi)}\le e^a`$. No entropy, no Gibbs measures, no mean values.

**Proposition.** *For all $`M=2^K`$, $`K=0,1,2,\dots`$: $`\log|MT_0|\le7a+88M`$. Consequently, with $`a\le5.25q`$ and $`q\le M<2q`$, $`|q(T)\,T_0|\le e^{213\,q(T)}`$.*

*Proof.* For $`r\ge0`$ let $`B_r=\{\chi:E(\chi)\le r\}`$ and $`V(r)=\log|B_r|`$. Each element of $`B_r`$ contributes at least $`e^{-r}`$ to $`\sum e^{-E}`$, and $`0\in B_r`$. So $`V`$ is nondecreasing and $`0\le V(r)\le a+r`$. For a finite set $`A\subset\Gamma`$ let $`N(A,r)`$ be the smallest number of translates $`z+B_r`$, $`z\in\Gamma`$, which cover $`A`$.

(1) *$`N(B_R,r)\le|B_{2R+r/2}|/|B_{r/4}|`$ for $`R,r\ge0`$.* Choose $`x_1,\dots,x_n\in B_R`$ with $`E(x_i-x_j)>r`$ for $`i\ne j`$, with $`n`$ as large as possible. Then the sets $`x_i+B_r`$ cover $`B_R`$. The sets $`x_i+B_{r/4}`$ are disjoint: if $`x_i+u=x_j+v`$ with $`u,v\in B_{r/4}`$ and $`i\ne j`$, then $`E(x_i-x_j)=E(v-u)\le2E(v)+2E(u)\le r`$, a contradiction. By (B.6) they are contained in $`B_{2R+r/2}`$. Compare the numbers of elements.

(2) *Let $`m`$ be even. Every $`x\in mT_0`$ is of the form $`x=2x'+w`$ with $`x'\in\frac m2T_0`$ and $`E(w)\le2(\log2)m`$.* Write $`x=t_1+\dots+t_m`$ with $`t_i\in T_0`$ and $`d_j=t_{2j}-t_{2j-1}`$. By (B.6) $`E(d_j)\le4\log2`$. By (B.5) for all $`u,d`$ one of the numbers $`E(u+d)`$, $`E(u-d)`$ is at most $`E(u)+E(d)`$. So one can choose signs $`\sigma_1,\sigma_2,\dots`$ one after the other such that $`w=\sum_{j\le m/2}\sigma_jd_j`$ satisfies $`E(w)\le\sum E(d_j)\le2(\log2)m`$. Let $`x'`$ be the sum of the elements $`t_{2j-1}`$ with $`\sigma_j=1`$ and $`t_{2j}`$ with $`\sigma_j=-1`$. Then $`x-2x'=w`$.

(3) *$`N(mT_0,m)\le N(\frac m2T_0,\frac m2)\cdot|B_{14.5m}|/|B_{m/4}|`$ for even $`m`$.* Let the sets $`z_i+B_{m/2}`$ cover $`\frac m2T_0`$. For $`x=2x'+w`$ as in (2) and $`x'\in z_i+B_{m/2}`$ we have
```math
E(x-2z_i)=E\bigl(2(x'-z_i)+w\bigr)\le2\cdot4\cdot\tfrac m2+2\cdot2(\log2)m<7m .
```
So the sets $`2z_i+B_{7m}`$ cover $`mT_0`$, and by (1) with $`R=7m`$, $`r=m`$ each of them is covered by at most $`|B_{14.5m}|/|B_{m/4}|`$ translates of $`B_m`$.

(4) Since $`T_0\subset B_{\log2}\subset B_1`$, $`N(T_0,1)=1`$. By (3) for $`m=2,4,\dots,M`$
```math
\log N(MT_0,M)\le\sum_{j=1}^K\bigl(V(14.5\cdot2^j)-V(2^j/4)\bigr).
```
A number lies in at most $`6`$ of the intervals $`(2^j/4,\,14.5\cdot2^j]`$, because $`58<2^6`$; $`V`$ is nondecreasing and has values in $`[0,a+14.5M]`$ on all of them. So the sum is at most $`6(a+14.5M)=6a+87M`$. Finally $`|MT_0|\le N(MT_0,M)\,|B_M|\le e^{7a+88M}`$. $`\square`$

The place where the logarithm disappears is the same as in Section 4: all scales use the same function $`V`$, and the intervals overlap at most six times. This proof is independent of (R1), (R2), of the standard facts on mutual information and of (B.7)–(B.9). So an error in the entropy part could not harm the qualitative statement. For torsion-free groups the second construction (Section 6) replaces Steps 1 and 2. Together with the proposition it is a second proof of the whole theorem for these groups; the two proofs have only Fact 1 and the idea of a function $`E`$ with (B.5) in common.

## 6. The second construction of $`\rho`$

I checked every assertion of that section. It is right, with the stated constants ($`14\cdot5.57+33\log2=100.9<101`$). $`\rho\ge0`$ and $`\sum\rho=e^{h(\lambda)}`$: the Fourier coefficients of $`g_\lambda`$ are nonnegative and have the sum $`g_\lambda(0)=1`$. $`1-\rho(t)=\partial_th(\lambda)\le h(\lambda)/(12q)`$: at the maximum $`\partial_th\le\mu`$ on $`T`$ with equality where $`\lambda_t>0`$, so $`12q\mu=\sum\lambda_t\partial_th\le h(\lambda)-h(0)=h(\lambda)`$ by concavity. Two proofs are missing in the text. If the section stays, add:

*The bound for $`h`$.* Let $`J=24q`$ and let $`y_1,\dots,y_J`$ be independent random elements of $`T`$ with the law $`\lambda/(12q)`$. As $`|\frac{1+z}2|^2=1-\frac12(1-\mathrm{Re}\,z)`$ for $`|z|=1`$,
```math
𝔼\prod_{i\le J}\Bigl|\frac{1+y_i(x)}2\Bigr|^2=\Bigl(1-\frac1{24q}\sum_t\lambda_t(1-\mathrm{Re}\,t(x))\Bigr)^{24q}\le g_\lambda(x).
```
For fixed $`y_i`$ the integral of the product over $`G`$ is $`4^{-J}`$ times the number of pairs $`(I,I')`$ of subsets with the same sum, hence at least $`1/B(J)\ge(24e)^{-q}`$ by Fact 1 and the Cauchy–Schwarz inequality. So $`h(\lambda)\le q\log(24e)`$. (The text states the weaker bound $`q\log(48e)+\log2`$.)

*The correlation inequality* (a special case of J. Ginibre, *General formulation of Griffiths' inequalities*, Comm. Math. Phys. 16 (1970), 310–328; I had no access to that paper, so here is a proof). *Let $`H`$ be a compact abelian group whose dual group has no element of order $`2`$, let $`\psi_1,\dots,\psi_n,\varphi,\varphi'`$ be characters of $`H`$, $`J_j\ge0`$, and let $`P`$ be the probability measure with a density proportional to $`\exp(\sum J_j\mathrm{Re}\,\psi_j)`$. Then $`\int\mathrm{Re}\,\varphi\,\mathrm{Re}\,\varphi'\,dP\ge\int\mathrm{Re}\,\varphi\,dP\int\mathrm{Re}\,\varphi'\,dP`$.* Proof: the difference of the two sides is
```math
\tfrac12\iint(\mathrm{Re}\,\varphi(x)-\mathrm{Re}\,\varphi(y))(\mathrm{Re}\,\varphi'(x)-\mathrm{Re}\,\varphi'(y))\,dP(x)\,dP(y).
```
Substitute $`x=u+v`$, $`y=u-v`$. The homomorphism $`(u,v)\mapsto(u+v,u-v)`$ of $`H\times H`$ is surjective, because the dual map $`(\psi,\psi')\mapsto(\psi+\psi',\psi-\psi')`$ is injective; so it maps the Haar measure to the Haar measure. Since $`\mathrm{Re}\,\varphi(u+v)-\mathrm{Re}\,\varphi(u-v)=-2\,\mathrm{Im}\,\varphi(u)\,\mathrm{Im}\,\varphi(v)`$ and $`\mathrm{Re}\,\psi(u+v)+\mathrm{Re}\,\psi(u-v)=2\,\mathrm{Re}\,\psi(u)\,\mathrm{Re}\,\psi(v)`$, one has to integrate, up to a positive factor,
```math
4\,\mathrm{Im}\,\varphi(u)\,\mathrm{Im}\,\varphi'(u)\;\mathrm{Im}\,\varphi(v)\,\mathrm{Im}\,\varphi'(v)\;\exp\Bigl(2\sum_jJ_j\,\mathrm{Re}\,\psi_j(u)\,\mathrm{Re}\,\psi_j(v)\Bigr).
```
After the expansion of the exponential function each term is a nonnegative number times $`k(u)k(v)`$ with a real function $`k`$, and its integral is a square. $`\square`$

*Application:* $`H=G\times G`$, the weight $`\exp(\sum\lambda_t(\mathrm{Re}\,t(\alpha+\beta)+\mathrm{Re}\,t(\alpha-\beta)))`$, $`\varphi(\alpha,\beta)=\chi(2\alpha)`$, $`\varphi'(\alpha,\beta)=\chi'(2\beta)`$. The weight does not change under $`\alpha\mapsto-\alpha`$ or $`\beta\mapsto-\beta`$; so the imaginary parts do not contribute, and the inequality is (B.2), because $`\rho(\chi)^2=\int\chi(2\alpha)\,dP`$ (take $`\chi'=0`$) and $`\rho(\chi')^2=\int\chi'(2\beta)\,dP`$ (take $`\chi=0`$).

*Recommendation:* leave the section out. The construction of Step 1 is shorter, elementary, and holds in all groups.

## 7. Literature

**Result.** I found no statement like Theorem Q, and no stronger one. This is not a proof that it is new. The bound with the logarithm is standard. Read, at the places which are cited:

* **O. Regev, N. Stephens-Davidowitz,** *An inequality for Gaussians on lattices*, SIAM J. Discrete Math. 31 (2017), no. 2, 749–757, doi 10.1137/15M1052226; arXiv:1502.04796v3 (24 December 2016). Theorem 2.1: $`\rho(ℒ+x)^2\rho(ℒ+y)^2\le\rho(ℒ)^2\rho(ℒ+x+y)\rho(ℒ+x-y)`$ with $`\rho(A)=\sum_{a\in A}e^{-\pi|a|^2}`$; formula (4a) is (B.2). Same idea of proof: $`L\oplus L`$ is rotated, then the Cauchy–Schwarz inequality for the cosets. It applies to $`\ker\pi`$ after a scaling; if $`\ker\pi`$ has a smaller rank than $`m`$, the component orthogonal to its span contributes an equality.
* **I. D. Shkredov,** *Additive dimension and the growth of sets*, Discrete Math. 347 (2024), no. 9, 114077, doi 10.1016/j.disc.2024.114077; arXiv:2205.07296v1 (15 May 2022). The closest paper. Theorem 1: $`|nA|\ge|A|(\dim(A)/(C\log|A|))^{n-1}`$ for $`n\le C^{-1}\log|A|`$ and $`|nA|\ge(\dim(A)/4n)^{n-1}`$ for $`C^{-1}\log|A|\le n\le\dim(A)/4`$. Proposition 26 with (59): $`|nA|\le k(2nk+1)^{\dim_k(A)}`$; for $`k=1`$ and $`n=\dim(A)`$ this is the bound with the loss $`\log\dim(A)`$.
* **T. Schoen, I. D. Shkredov,** *Additive dimension and a theorem of Sanders*, J. Aust. Math. Soc. 100 (2016), no. 1, 124–144, doi 10.1017/S1446788715000324; arXiv:1404.2044v1. Bounds for $`\dim(A)`$ under small doubling or large energy (Theorems 1, 2, 13). I saw no upper bound for $`|nA|`$ in terms of $`\dim(A)`$ there.
* **B. Bedert,** *On unique sums in Abelian groups*, Combinatorica 44 (2024), no. 2, 269–298, doi 10.1007/s00493-023-00069-w; arXiv:2303.15134v2. Proposition 1: $`|\Sigma(Z)|\le\binom{|Z|}d\binom{|Z|+d}d`$ for the subset sums of a multiset $`Z`$ with $`d=\dim(Z)`$; Corollary 1: $`|\Sigma(Z)|\le(4|Z|/d)^{2d}`$, and an example which shows that the factor $`\log(|Z|/d)`$ is necessary there. This is of the type of Fact 1: it treats one multiset. $`qT_0`$ is the union of the sets of subset sums of all sequences of $`q`$ elements of $`T\cup(-T)`$; Theorem Q controls this union.
* **V. F. Lev, R. Yuster,** *On the size of dissociated bases*, Electron. J. Combin. 18 (2011), no. 1, #P117, doi 10.37236/604; arXiv:1005.0155v1. Theorems 1 and 2 (sizes of maximal dissociated subsets of $`\{0,1\}^n`$ and in general).
* **P. Candela, H. A. Helfgott,** *On the dimension of additive sets*, Acta Arith. 167 (2015), 91–100, doi 10.4064/aa167-1-5; arXiv:1407.4987v2. Theorem 1.4 (comparison of different notions of dimension, with the logarithm).
* **Z. Wang,** *A quantitative converse to Bourgain's sign-sequence theorem*, Zenodo, 27 December 2026, doi 10.5281/zenodo.25675095, Lemma 2.3: a bound for the number of sums of the type of Fact 1, with the logarithm.
* **Z. Li,** *The minimum size of sets with no unique sums*, Zenodo, 20 December 2026, doi 10.5281/zenodo.25440649. A bound for iterated sumsets of sets without unique sums, by mutual information and several scales. Another statement, a related method. **J. Hou, K. Yang,** arXiv:2612.42742v1 (26 December 2026), Theorem 1.2: a related bound for sets without unique sums, with the factor $`\log(2h)`$.
* **B. Letwin, V. Reis, T. Rothvoss,** *Strongly log-concave measures and lattices*, arXiv:2610.29238v2 (23 October 2026): a covering theorem for lattices; **M. Lupini,** *Bohr separation and interpolation for Fourier Sidon sets*, Zenodo, 24 December 2026, doi 10.5281/zenodo.25598615: its use for Sidon sets. I saw no statement like Theorem Q there.
* **J. Bourgain,** *Sidon sets and Riesz products*, Ann. Inst. Fourier 35 (1985), no. 1, 137–148, doi 10.5802/aif.1003; **I. D. Shkredov,** *On sumsets of dissociated sets*, Online J. Anal. Comb. 4 (2009), arXiv:0712.1074v1; **G. Pisier,** arXiv:1607.01053 (survey, passages): no such statement at the places which I read.

*Chang's theorem and its refinements* bound the additive dimension of a large spectrum, or of a large part of it, from above (for example Theorem 1.1 in arXiv:0712.1074v1; T. F. Bloom, arXiv:1405.5800v2, Theorem 1.6). They do not bound the sumsets of a set of given dimension; so they can be combined with Theorem Q, but they do not contain it.

**Searches (31 December 2026).** arXiv API: dissociated and sumset; "quasi-independent" and Sidon; "additive dimension"; "dissociated set", "dissociated subset", "dissociated bases"; "Chang's theorem" and spectrum; "higher sumsets"; "iterated sumsets"; entropy or "mutual information" and sumset; "unique sum(s)"; Rudin and Chang; "Bohr set(s)"; "quasi-independent" in math.CA and math.FA; Rothvoss and lattice. OpenAlex: 14 full-text queries with combinations of dissociated, quasi-independent, additive dimension, Bohr set, covering number, metric entropy, theta function, lattice Gaussian, sumset. zbMATH Open: "dissociated set sumset" (2 results), "additive dimension sumset" (the first 12 looked at), "quasi-independent Sidon entropy" (2), "dissociated Bohr set" (0). Crossref for the bibliographic data.

**Not read, because not openly available to me:** J. Ginibre, Comm. Math. Phys. 16 (1970); G. Pisier, Bull. Amer. Math. Soc. 8 (1983), 87–89, and his paper of 1983 on entropy conditions and Sidon sets (Zbl 0539.43004); the book of T. Tao and V. Vu. The papers of Pisier and the book could contain related remarks.

## 8. Consequences 3 to 5

* **Consequence 2** (it is used in 3): I checked the proof of Proposition C (b) of [SF] with $`C_0=e^{97}`$. It uses the inequality for all finite $`T\subset\Gamma`$ with $`q(T)\ge1`$ and holds in all abelian groups. Right.
* **Consequence 3, Theorem B without (F):** $`\langle A\rangle`$ has (F) with an absolute constant, so $`\beta_0`$ depends only on $`\kappa,\delta`$. Right. **Statement (I):** (0.3) of [SF] is (0.1) of [W], $`G`$ is connected if and only if $`\Gamma`$ is torsion-free, and one takes $`\beta=\min(\beta_0,\frac12)`$, $`C_0=3`$, $`c_0=\frac14`$, $`K_0=1`$. The condition $`|A|\ge K_0d`$ is not needed. Right. I used Theorem B of [SF] as it is stated there; its proof is the subject of other audits.
* **"(II) alone":** I followed the deduction in [W], Section 3, for a fixed torsion-free $`\Gamma`$. $`\kappa`$ is chosen with $`3\kappa^2\le s_0`$, then $`\delta`$ by Fact 1 of [BE], $`\beta`$ by (I), $`c_3`$ by (II), $`\delta'`$ by Fact 1. All sets $`A`$ which occur are finite subsets of $`\Lambda'\subset\Gamma`$, with $`d=d(A)`$. (I) and (II) are used only for them; the theorems of Rider and Pisier and the monotonicity of $`F`$ hold in all groups. So the sentence is right in the form of F4. In [W] one bracket is enough for this (W6 below).
* **Consequence 4:** right: Proposition C (b) needs no hypothesis on torsion, and Lemma 4 of [SF] does. **Consequence 5:** right, and it should stay as visible as it is. Question 1 of [W] (Bohr sets, with the supremum over $`T`$) does not follow from Theorem Q in any way that I see; it stays a question.

## 9. Texts for [SF] and [W]

They are in a separate file: nine changes in [SF] (S1–S9) and eight in [W] (W1–W8), with old and new texts. (Added for the publication: this file is not published. All these changes are carried out in the two published notes; a few of them are merged there with changes that go back to the audits of these notes.) Most changes are dated brackets. In short: [SF] says at the four places where Question Q is mentioned as a question, and after Theorem B, that it is answered and that (F) always holds; [W] says at the beginning, in Section 2, after (I), after (II), in Section 4 and in the list of sources that (I) is proved for connected groups, that (I) is open for groups which are neither torsion-free nor of bounded exponent, and that (II) is open.

## 10. Tests (evidence, not proof)

All programs and outputs are in `checks/question-q-2/`; they were written independently of the programs of the author.

* `s1_examples.py`: the construction of Step 2 for 21 sets ($`T_1`$–$`T_4`$, Hadamard rows for $`n=2,4`$, dyadic sets, intervals, roots, all of $`ℤ/7`$, $`ℤ/31`$, $`ℤ/101`$, $`𝔽_2^6`$, $`𝔽_3^4`$, a basis of $`𝔽_2^8`$, $`ℤ/4\timesℤ/2\timesℤ/8`$). (B.2) for all pairs (violated by at most $`1.2\cdot10^{-13}`$ in the logarithm, rounding), $`m<20q`$ (largest $`m/q=2.00`$), $`a\le5.25q`$ (largest $`a/q=1.214`$), $`|T_0|\le2e^a`$, $`\min_{x'}E(x-2x')\le2(\log2)m`$ for every $`x\in mT_0`$ (largest quotient of the two sides $`0.452`$), (B.1) and the bound of Section 5: no violation.
* `s2_recursion.py`: 14 sets; the suprema $`I_m(\beta)`$ computed as channel capacities (algorithm of Blahut and Arimoto); (B.9), (R1), (R2), (1) of Section 5: no violation.
* `s3_second_construction.py`: 9 sets in $`ℤ`$ and $`ℤ^2`$: $`\rho\ge\frac12`$ on $`T`$, $`h\le q\log(48e)+\log2`$, (B.2): no violation.
* `s4_table.py`: exact values of $`q(T)`$ and $`|q(T)T_0|`$; local search.
* `s5_exact.py` (integers and fractions): (B.3) for all coefficients up to degree 18 in 60 cases, 6 types of groups with elements of order 2 among them; (B.2) with exact lower and upper bounds, 4250 pairs: no violation.
* `s6_covering.py`: 8 sets, all $`M=2^K`$ up to 4, 8 or 16: step (3) of Section 5 with greedy coverings, and the inequality $`\log|MT_0|\le V(M)+\sum_j(V(14.5\cdot2^j)-V(2^j/4))`$: no violation; the number 31585 in Section 3 (exact).
* Programs of the author: `t7`, `t8`, `t9`, `t9b` run as delivered and confirm the text; `t10` runs with the missing module (F1).

## 11. Limits

I did not audit Theorem B of [SF] again; I used its statement. I did not read the papers listed at the end of Section 7. A search of the literature on one day cannot exclude that Theorem Q is known. I did not try to improve constants.
