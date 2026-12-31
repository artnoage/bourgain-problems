*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the paper or the note on which it is based; the same agent had written `AUDIT-TILDE-PROBLEM-ALL-GROUPS-C.md`, a report on another part of the note, before. No human has checked the paper or this report. The object is the paper `papers/p034-tilde-problem-discrete-abelian-groups.tex` in the version before the corrections (28 pages, sha256 of the .tex `074fbaa7bd8f8254d52a005f33876495226950857aa0809c29bf630260953717`); line numbers refer to that version. The part of this auditor: the abstract, Sections 1 to 5 and 9, "Provenance" and the bibliography line by line; it read the rest as a reader. The findings F1 to F9 are carried out in the paper, and so is the remark in F10 on the open scans; the book that is named at the end of F10 is not mentioned in the paper. The programs are in `checks/paper-tilde-problem-1/`. sha256 of the original report: `dd86063574b9050a72ccda713af84d7872ee88095b0994e988c50ebb92bb2534`.*

# Audit 1 of the paper "Sets with $`A(\Lambda)=\widetilde A(\Lambda)`$ are Sidon sets: the tilde problem for discrete abelian groups"

31 December 2026. My part: the abstract, Sections 1 to 5, Section 9, Provenance and the bibliography, line by line; the rest as a reader.

**Object.** `p034-tilde-problem-discrete-abelian-groups.tex`, sha256 `074fbaa7bd8f8254d52a005f33876495226950857aa0809c29bf630260953717`, and its PDF, 28 pages, sha256 `aa0c9fa8c5c4b1baf36b3cddd144d52c9bc177ddb493bfb6138237231b159fef`. The .tex compiles without errors and without undefined references, and the text of my PDF is identical with the delivered one on all 28 pages.

**Who I am.** I am an AI agent. I wrote the third of the four earlier reports on the note on which the paper is based. The paper takes (7.1), the iteration in 7.4, Lemma 6.1 and Appendix C from that report, so for these parts I am not an independent reader. That report did not cover any part that I read line by line now. I wrote down my opinion before I opened the public notes and the four reports.

## 1. Verdict

**The paper as a whole: VALID WITH MINOR FIXES.** I found no mathematical error, no gap and no circular argument. I went through Sections 2 to 5 three times and derived every step again, with all constants. The fixes concern a missing credit (F1), one sentence on compact sets that is too general (F2), one implication in the outline that needs a bound which is not mentioned there (F3), remarks on the literature (F4 to F6), the missing description of the audits (F7) and wording (F8).

| Statement | Line | Verdict | The constants depend on |
|---|---|---|---|
| Theorem 1 | 94 | VALID (Section 7 as reader) | the Sidon constant on $`\delta`$, $`\lvert\Phi\rvert`$, $`\lvert\Psi\rvert`$ of Lemma 2.1, so only on $`\Lambda`$ |
| Theorem 2 | 102 | VALID (Section 6 as reader) | $`C(\Lambda)`$ on $`\delta`$, $`\lvert\Phi\rvert`$, so only on $`\Lambda`$ |
| Corollary 3 (a), (b), (c) | 113 | VALID (as reader) | only on $`\Lambda`$ |
| Lemma 2.1 | 192 | VALID | $`\delta,\Phi,\Psi`$ only on $`\Lambda`$ and $`c`$ |
| Proposition 3.1 | 273 | VALID | $`H(\eta)`$ only on $`\eta`$ |
| Corollary 3.2 | 279 | VALID | the same $`H(\eta)`$ |
| Lemma 3.3 | 289 | VALID | no constant |
| Lemma 3.4 | 315 | VALID | no constant |
| Lemma 3.5 | 345 | VALID | $`c_1`$ is absolute |
| Corollary 3.6 | 400 | VALID | $`c_1C'^{-2}`$ |
| Lemma 4.1 (a) to (d) | 446 | VALID | $`C=\max(1,H(\frac14))`$ is absolute |
| Proposition 5.1 | 504 | VALID | $`C_\delta`$ only on $`\delta`$ |
| Lemma 6.1 | 650 | VALID (as reader) | no constant |
| Proposition 7.1 | 711 | VALID (as reader) | absolute |
| Proposition 8.1 | 833 | VALID (as reader) | as stated |
| Lemma A.1, Proposition B.1, Lemma C.1 | 905, 994, 1058 | VALID (as reader) | as stated |
| Remarks without proof: Baire; random thresholds | 252, 440 | correct, derived in Part 5 | |
| Section 2.2, (i) and (ii) | 179 to 187 | correct | |
| Section 9 | 885 to 897 | the mathematical claims are correct, and so are the claims on the literature, as far as I could open the sources; see F4, F5, F9 | |

No constant is used before it is chosen. The chain is: $`\Lambda`$ and $`c=c_*`$ give $`\delta,\Phi,\Psi`$; $`c_1=(2048\,e^2C_{\mathrm K}^2)^{-1}`$, $`C_2=2048/c_1`$, $`C_3=66^2\sqrt2\,e`$, $`C_4(\eta)=4\log(C_3\eta^{-5})+2`$, $`H(\eta)=2C_2C_4(\eta)\eta^{-2}`$; $`C=\max(1,H(\frac14))`$; $`C_\delta=\frac4{\eta^2}\max\{H(\eta),\log\frac4\eta\}`$ with $`\eta=\delta/18`$; then $`M`$ from $`\delta`$ and $`C`$, and $`D_3`$, $`D`$ from $`\delta,|\Phi|,|\Psi|`$.

## 2. Findings

All findings are minor.

**F1. The credit to Bourgain is incomplete (lines 622 and 140).** Remark (ii) after Proposition 5.1 credits his proof of [B1, Proposition 16] with the duality and with the replacement of $`g`$ by a polynomial with few characters. That proof contains a third step of the method: the convolution with a positive function $`p`$, $`\int p=1`$, whose transform has a small support (Lemma 11 there: $`\log|\mathrm{supp}\,\hat p|\le|I|^2`$ for a maximal dissociate subset $`I`$). So the scheme "separation, positive kernel with a small spectrum, few functions" is his. Different are the kernel, which comes from entropy, and the last step, the volumes. This should be corrected before release. Text for line 622:

```latex
(ii) Three parts of the method are in Bourgain's proof of \cite[Proposition~16]{B1}: the duality in Step~1, the convolution with a positive function of integral $1$ whose transform has a small support (Lemma~11 there), and the replacement of a combination of characters by one with few characters (Lemma~12 there).
```

Text for the end of the paragraph "Volumes" (line 140):

```latex
The duality, the convolution with a positive kernel whose transform has a small support, and the choice of $g$ from a small family of functions are also steps of Bourgain's proof of \cite[Proposition~16]{B1}. What is different is the kernel, which comes here from the entropy estimate, and the last step, the comparison of volumes.
```

**F2. "For compact subsets $`E`$ of the real line … the question is older" is too general (line 127).** For uncountable $`E`$ the answer can be no, for a reason that is in the cited paper itself: if every portion of $`E`$ supports a nonzero measure whose transform tends to $`0`$, then $`A(E)=\widetilde A(E)`$ (Helson, quoted in [KM1, p. 59]; also in the introduction of [KM2]). An interval has this property and is not a Helson set. Katznelson and McGehee asked the question for countable $`E`$. Text:

```latex
For countable compact subsets $E$ of the real line, with Helson sets in place of Sidon sets, the question is older. (For uncountable compact sets the answer can be negative: an interval $E$ is not a Helson set, but $A(E)=\tA(E)$ by a theorem of Helson that is quoted in \cite[p.~59]{KM1}; see also \cite[Introduction]{KM2}.)
```

**F3. One implication in the outline is false as it stands (line 142).** The text says "we get $`f(m)\le Cm\log(2+f(Mm)/m)`$ with a constant $`M`$, and this implies $`f(m)\le Cm`$". The inequality alone does not imply this: $`f=\infty`$ satisfies it, and so does every $`f`$ for which $`f(m)/m`$ grows like an iterated exponential. One needs an a priori bound. The proof in 7.4 has it, namely (7.1), so only the outline is concerned. Text:

```latex
and together with the trivial bound $f(m)\le3^m$ this implies $f(m)\le Cm$
```

**F4. The dichotomy problem (line 893).** What is said there is correct, but three things are missing.

- According to its abstract the proof in [Uy] is formally verified in Lean (I have not checked this). The paper says only "claimed" and "not refereed".
- There is a known deduction of a related statement from the dichotomy. C. Graham observed that a positive solution implies the following: if every $`\hat\mu|_\Lambda`$, $`\mu\in M(G)`$, is also the restriction of the transform of a discrete measure, then $`\Lambda`$ is a Sidon set. See [B1, Theorem 3 and Section 5], where Bourgain proves this without the dichotomy. An expert will think of it when he reads "We know no way to deduce Theorem 1 …". I tried to carry the argument over to (T) and did not succeed. As I reconstruct it, one passes to a subset of $`\Lambda`$ on which blocks can be glued together, and for (T) it is not clear that subsets inherit the property.
- For compact sets the analyticity of $`A(E)`$ does not exclude $`A(E)=\widetilde A(E)`$: an interval has both. For countable $`E`$ the step from "$`A(E)`$ is analytic" to "only entire functions operate on $`\widetilde A(E)`$", which would give $`A(E)\ne\widetilde A(E)`$, is an open question in [KM2, Section 5, question (6)].

This matters, because a machine-written summary of a search engine already says that [Uy] would settle the tilde problem on $`ℤ`$. Neither the Zenodo record nor the text of [Uy] says this, and I see no such deduction. I proposed a text.

**F5. Other notes of the collection (line 887).** Two notes with further results on (S) are named. Three more in the same folder belong here: `NOTE-SETS-WITH-PROPERTY-S.md` (necessary conditions), `NOTE-QUASI-INDEPENDENT-SUBSETS-OF-PROPORTIONAL-RANK.md` (a positive answer for a class of sets in arbitrary groups) and `NOTE-TRANSFERENCE-AND-FINITE-GROUPS.md` (a positive answer for further sets, and a reduction to finite groups). I read only their statements, not their proofs. I proposed a text.

**F6. Section 1.1 does not say how the old papers were read (line 89).** The quotations of Blei and of Graham and McGehee come from the index of a search engine in which the tilde sign is lost, but only the bibliography says so. In the bibliography it is said clearly for every item concerned ([Bl], [B1], [GM], [KM1], [KM2], [P83], [PS0]). For [B84] and [B87] the body also says that only the reviews were read (lines 125 and 893). One sentence in 1.1 is enough:

```latex
(Several of the older works were accessible to us only in part, in the index of a search engine, or only through a review. For each item the bibliography says what was read.)
```

**F7. The description of the audits of the paper is still missing in line 1122.** An accurate sentence on this audit, if the corrections are made: "The first audit report (abstract, Sections 1 to 5 and 9, bibliography) derives every step of Sections 2 to 5 again and found no mathematical error; the corrections of credits and of remarks on the literature for which it asked were made afterwards. Its author also wrote the third of the four reports named above."

**F8. Wording.**

- Line 123: "does not follow from these statements" should be "does not follow directly from these statements".
- Line 148: "we do not compute them" is not quite true, since $`H(\eta)`$, $`C_\delta`$ and $`16\cdot(21220)^2D^2`$ are written down. Better: "we have not tried to make them small".
- Line 150: the plan of the paper does not mention Section 9.
- Line 179: the definition of $`\widetilde A(\Lambda)`$ in 1.1 is literally that of [Bl, Introduction]. This is worth saying, because it shows that the quoted question is exactly (T).
- Line 606: add "If $`\mathrm{vol}\,𝒦(𝐠)=0`$, there is nothing to prove."
- The kernel in (2.3) and Euler's number have the same letter $`e`$. No confusion arises; I leave it.

**F9 (optional). The grid in Section 9 (line 889).** The conclusion that $`\Lambda=\{s_i+t_j\}`$ does not have (S) is correct. But it rests on Proposition 14 of [B1], which was read in a garbled index text; [B1] writes "products of $`r`$ elements of $`D`$" without "different", and the paper says how it reads this. Part 5.4 gives a direct proof from Lemma 2.1. Theorem B or Corollary C of `NOTE-SETS-WITH-PROPERTY-S.md` would also do; I read only the statements.

**F10 (optional). Bibliography.** I found no error in any item. In this audit [KM1] and pp. 191–192 of [HMP] were compared with open scans; the bibliography could say this. [B1] also refers to p. 165 of the book *Sidon Sets* of López and Ross (1975) for the problem of Pigno and Saeki. The paper does not mention this place, and it was not accessible to me.

## 3. The critical points

**(a) Lemma 2.1.**

- *Quantifiers.* The negation is right: for one $`c<1`$ and for all $`\delta,\Phi,\Psi`$ there is a bad triple. In the construction $`\delta_{J+1},\Phi_{J+1},\Psi_{J+1}`$ are fixed by $`P_J`$ and $`p_1,\dots,p_J`$ before the triple is taken.
- *Disjoint sets.* The $`F_j`$ are disjoint because $`\Phi_{J+1}`$ contains the earlier ones.
- *Formula (2.7).* The term $`\psi=\chi`$ gives exactly $`\hat P_J(\chi)`$, because $`\int g=1`$. All other differences $`\chi-\psi`$ lie in $`(R+\Psi)\setminus\{0\}`$.
- *Signs.* $`\int p\,d\mu=\sum\hat p(\gamma)\hat\mu(-\gamma)`$, so for $`p\in C_\Lambda`$ the coefficients on $`-\Lambda`$ count, and $`0\in R`$ controls the mass. The tail is at most $`c/16\le c/8`$.
- *Uncountable $`\Lambda`$.* Only countably many choices are made, and nothing is assumed on $`\Lambda`$.
- *The element $`0`$.* If $`0\in\Lambda`$ and $`c<1`$, then $`p=1`$ and $`\nu=dx`$ show that $`0\in\Phi`$. This does no harm.
- *Torsion.* $`|H\cap(H+\gamma)|=|W|\prod_j(N-|a_j|)`$ is correct, also for $`r=0`$.

**(b) Section 3.**

- *Lemma 3.3.* $`\sum_j(2j+1)2^{-j-1}=3`$ gives $`12w^2`$ on each side, so $`24w^2`$.
- *Lemma 3.4.* $`\mathrm{Var}\,f(i)\ge\eta^2/8>\frac{24}{256}\eta^2=24w^2`$, and $`\sqrt{1-\beta}+\sqrt{\beta/2}\ge1`$ on $`[0,\frac12]`$. The count of the additional pairs is right.
- *Lemma 3.5.* The parity argument gives $`\int\chi_i\,d\mu_\varepsilon=\vartheta\varepsilon_i`$ with $`\vartheta=1`$ for real parts and $`\vartheta=\mathrm i`$ for imaginary parts. The bound $`\tau B\sqrt{v/\ell}\le\frac14`$ holds exactly for $`\ell\ge\tau v/4`$. Repeated members, inverse pairs and elements of order $`2`$ are counted correctly.
- *Proposition 3.1.* "$`X`$ is finite" is justified: every finite subset of $`X`$ has at most $`\exp(H(\eta)q)`$ elements. The case $`q=0`$ is consistent.
- *Corollary 3.6, derived by me.* By Hahn–Banach on $`C_A`$ there are measures of norm at most $`C'`$ with $`\int\gamma\,d\mu_\varepsilon=\varepsilon_\gamma`$. Averaging over the signs gives $`\|\sum a_\gamma\gamma\|_p\le C'C_{\mathrm K}\sqrt p\,\|a\|_2`$. Then one counts relations and thins out as in Lemma 3.5 with $`w'=1/C'`$; the hypothesis $`0\notin A`$ replaces "$`r_i`$ is not constant". The constant $`c_1C'^{-2}`$ is right.

**(c) Lemma 4.1.** In (b) the mean of $`1-\hat\kappa`$ over $`A`$ is $`\frac12\int\rho_A(x,0)^2d\kappa\le\frac1{32}`$. In (d) only $`B`$ has to be quasi-independent. The element $`\psi`$ occurs only in $`|\int\overline\psi F\,d\kappa|\le\int|F|\,d\kappa`$ and disappears there; the exponential moments concern $`F=\sum\theta_bb`$ alone. The value $`\lambda=\delta/4`$ gives the constant $`\delta^2/8`$. In Section 7 this is used for $`\psi\in\Psi`$, where $`\psi-B`$ is in general not quasi-independent. So the remark in line 460 is to the point.

**(d) Proposition 5.1.** $`C_\delta`$ depends only on $`\delta`$, not on $`|A_1|`$, $`|𝒮|`$ or $`\Gamma`$.

- *Step 1.* $`𝒟`$ is convex and has interior points. The functions $`h=-tv`$ give $`\sigma\ge0`$, the constant $`h=2c_*`$ gives $`\int f\,d\sigma\ge2c_*`$, and $`h=\mathrm{Re}\,g_{ta}+2c_*-\delta t\|a\|_1`$ gives $`|\hat\sigma|\le\delta`$ on $`𝒮`$. For $`\max u\ge0`$ one needs $`0\notin A_1`$ and $`0\notin𝒮`$.
- *Step 2.* The loss is $`6\beta\eta=\frac{2\sqrt2}3c_*<c_*`$.
- *Step 3.* $`M_t`$ is convex by Brunn–Minkowski and invariant under translations. The orbit is compact, and its mean is $`0`$ because $`0\notin𝒮`$. At the end $`4-\log4>2`$.
- *Degenerate case.* For $`𝒮=\emptyset`$ the hypothesis forces $`A_1=\emptyset`$, and the statement is consistent.

**(e) Section 9.** The equivalent form of the question of Pigno and Saeki is correct. For the grid, $`q(A)`$ is the number of vertices minus the number of components (rank over $`𝔽_2`$), and $`ab\le(a+b-1)^2`$ gives $`|A|\le q(A)^2`$, while $`|A|=n^2`$ and $`q(A)=2n-1`$ for full blocks. Proposition 14 applies with $`D=\{s_i\}\cup\{t_j\}`$, $`r=2`$. The sets with Sidon constant at most $`n`$ form a closed subset of $`2^\Gamma`$ for every $`\Gamma`$, so the statement on $`F_\sigma`$ is right. The other statements agree with the sources that I could open.

**(f) What was asked, and what is new.**

- Blei (1974) asked (T) for arbitrary discrete $`\Gamma`$, with the same definition of $`\widetilde A(E)`$ as in the paper. His Theorem A is reported correctly.
- Graham and McGehee, Section 13.8, ask for sets of integers: (T) under the name "tilde problem", and (S) with "Perhaps".
- Pigno and Saeki ask (S) for compact $`G`$. The quotation is exact (scan of p. 91).
- The abstract of [GM, Chapter 12] gives definition (i) of Section 2.2, and the introduction of [KM2] (p. 419) gives definition (ii). The paper reports both correctly.
- The paper claims only "We have found no earlier solution … in the sources that we could read" (line 131). This is not too strong. I searched again (search engine, zbMATH Open) and found none.

**(g) Attempts to refute Theorems 1 and 2.** No contradiction appeared.

- $`\Lambda=\Gamma`$ infinite: Theorem 1 says that every infinite compact abelian group carries a measure with $`\hat\mu\in c_0(\Gamma)`$ that is not absolutely continuous. This is true.
- $`\Lambda=\{1,2,\dots\}\subsetℤ`$: by the theorem of F. and M. Riesz, (T) would make every measure with $`\hat\mu\to0`$ absolutely continuous. This is false, so $`\Lambda`$ does not have (T), as Theorem 1 says.
- Finite sets, a Sidon set plus finitely many points, $`0\in\Lambda`$, elements of order $`2`$, uncountable independent sets: these are Sidon sets, and both theorems are consistent with them.
- $`\Lambda=\{2^i+2^j:0\le i<j\}\subsetℤ`$: regard a finite $`A\subset\Lambda`$ as a graph with the edges $`\{i,j\}`$. A maximal matching is quasi-independent, because $`\sum\varepsilon_k2^k=0`$ with $`\varepsilon_k\in\{-1,0,1\}`$ holds only for $`\varepsilon=0`$. The edges at one vertex are a translate of a subset of the Sidon set $`\{2^j\}`$, so by Corollary 3.6 they contain a quasi-independent part of proportional size. Every edge meets the matching, so $`|A|`$ is at most twice the size of the matching times the maximal degree, and $`|A|\le Cq(A)^2`$. So $`\Lambda`$ satisfies the inequality of Theorem 2. But it is not a Sidon set (for $`j\le n`$ there are about $`n^2/2`$ elements, and $`q\le n+O(\log n)`$), and it does not have (S) by [B1, Proposition 14] with $`D=\{2^i\}`$ and $`r=2`$. So the inequality is not sufficient for (S) in $`ℤ`$ either. The paper could say this, because $`ℤ`$ is the group in which the question is open.

## 4. Numerical tests (no proof)

- `u1_kernel_entropy.py`: the kernel (2.3) with torsion, exact; Lemma 3.3 in 4000 random cases with $`w`$ close to $`\sigma/\sqrt{24}`$; Lemma 3.4 by brute force; the count in Lemma 3.5 (c) with repetitions, inverse pairs and elements of order 2.
- `u2_volume_duality_grid.py`: (5.9) for $`|A_1|=1`$ in 600 random cases (largest quotient 0.81); Step 1 of Proposition 5.1 as a linear program in 12 cases; the measure of Part 5.4 (largest coefficient 0.230, 0.162, 0.114 for $`N=2,4,8`$, while $`\int p\,d\nu\ge1/\pi`$).
- `u3_edge_sets_in_Z.py`: exact values of $`q(A)`$ for small sets of numbers $`2^i+2^j`$.

All tests agree with the statements.

## 5. Second derivations

The two most critical steps of my part are Lemma 2.1, the only place where the hypothesis enters, and Proposition 3.1, an entropy bound without a logarithm (with an additional factor $`\log q`$ Theorem 1 would not follow). The paper names the ideas of 5.1 and 5.2 in two remarks and refers to earlier reports for the details; I worked the details out before I opened those reports.

**5.1. Lemma 2.1 by Baire's theorem.** Let $`\Lambda`$ be countable, and let $`K`$ be the set of all functions $`\hat\mu|_R\in c_0(R)`$ with $`\mu\ge0`$ and $`\frac12\le\mu(G)\le1`$. It is nonempty and closed in $`c_0(R)`$ (weak-star cluster points; $`0\in R`$). For finite $`\Phi\subset\Lambda`$ let $`N_\Phi(\mu)=\sup\{|\int p\,d\mu|:p\in C_{\Lambda\setminus\Phi},\ \|p\|_\infty\le1\}`$. As $`-\Lambda\subset R`$, this is a lower semicontinuous function of $`\hat\mu|_R`$. By (S) or (T) there is $`f\in L^1(G)`$ with $`\int p\,d\mu=\int f(x)p(-x)\,dx`$ for $`p\in C_\Lambda`$. If $`h`$ is a trigonometric polynomial with $`\|f-h\|_1\le c/2`$ and $`\Phi=\Lambda\cap\,\mathrm{spec}\,h`$, then $`N_\Phi(\mu)\le c/2`$. So $`K`$ is the union of the countably many closed sets $`\{N_\Phi\le c/2\}`$, and one of them contains a ball of $`K`$.

After mixing with $`\frac34dx`$ and convolution with a kernel (2.3) we may take as its centre $`P_0\,dx`$ with a trigonometric polynomial $`P_0\ge0`$, $`\frac12<\int P_0<1`$. Put $`\Psi=-\mathrm{spec}\,P_0`$. Let $`g\ge0`$ be a trigonometric polynomial with $`\int g=1`$ and $`|\hat g|\le\delta`$ on $`(R+\Psi)\setminus\{0\}`$. Then $`|(P_0g_t)^\wedge-\hat P_0|\le\delta\|\hat P_0\|_1`$ on $`R`$ for all translates $`g_t`$. For small $`\delta`$ all measures $`P_0g_t\,dx`$ lie in the ball, so $`|\int P_0p_tg_t\,dx|\le c/2`$ for $`p\in C_{\Lambda\setminus\Phi}`$, $`\|p\|_\infty\le1`$. The mean over $`t`$ gives $`|\int pg\,dx|\int P_0\,dx\le c/2`$, so $`|\int pg\,dx|\le c`$. General $`\nu`$ follow by smoothing with (2.3).

*Uncountable $`\Lambda`$.* (S) and (T) pass to $`\Lambda\cap\Gamma_0`$ in the group $`\Gamma_0`$ for every subgroup $`\Gamma_0`$: lift measures by the Haar measure of the annihilator, and average $`f`$. If the lemma failed for $`\Lambda`$ and $`c`$, then one could close a countable subgroup $`\Gamma_0`$ under counterexamples for all $`(\frac1n,\Phi,\Psi)`$ in it, and the lemma would fail for the countable set $`\Lambda\cap\Gamma_0`$.

**5.2. Proposition 3.1 by random thresholds.** Let $`0<\eta\le1`$ and $`N=|X|\ge2`$. Choose $`(\alpha_j,t_j)`$, $`1\le j\le m`$, independently and uniformly in $`\{\mathrm{Re}\,\chi_i,\mathrm{Im}\,\chi_i\}\times[-1,1]`$. For $`x\ne y`$ in $`X`$ the mean of $`|\alpha(x)-\alpha(y)|^2`$ is at least $`\eta^2/2`$, so $`t`$ lies between $`\alpha(x)`$ and $`\alpha(y)`$ with probability at least $`\eta^2/8`$. Let $`m=\lceil32\eta^{-2}\log N\rceil\le34\eta^{-2}\log N`$. The probability that some pair is never separated is at most $`\frac12N^{-2}`$.

Call $`x`$ good if $`|\alpha_j(x)-t_j|\ge w':=\eta^2/200`$ for all $`j`$. This has probability at least $`(1-w')^m\ge4^{-w'm}\ge N^{-0.24}`$. So for some choice all pairs are separated and at least $`N^{0.76}-\frac1{2N}\ge N^{1/2}`$ points are good. They have different sign vectors in $`\{-1,1\}^m`$. By the lemma of Sauer and Shelah there is a shattered set of $`v\ge1`$ indices with $`N^{1/2}\le(em/v)^v`$. Lemma 3.5, applied to the half of them that belongs to real parts or to imaginary parts, gives $`v\le2q/(c_1w'^2)`$. With $`z=(\log N)/v`$ we get $`z\le2\log(34e\,\eta^{-2}z)`$, so $`z\le C(\eta)`$ and $`\log N\le C'(\eta)\,q`$.

**5.3. Inequality (5.9) in three lines.** The set of all $`(𝐠,h)\in V\times C_{A_1}`$ with $`\mathrm{Re}(\mathrm i^jh)\le3c_*+\mathrm{Re}\,g_j`$ on $`G`$ for $`0\le j\le3`$ is convex. By the inequality of Prékopa and Leindler $`F(𝐠)=\mathrm{vol}\,𝒦(𝐠)`$ is log-concave on $`V`$. It is invariant under translations, so Jensen's inequality gives $`\log F(0)=\log F(\int\tau_y𝐠\,dy)\ge\int\log F(\tau_y𝐠)\,dy=\log F(𝐠)`$.

**5.4. The grid $`\{s_i+t_j\}`$ does not have (S), directly.** Let $`(h_{ij})`$ be an $`N\times N`$ Hadamard matrix, $`U=N^{-1/2}(h_{ij})`$, let $`Y,Z`$ be independent standard Gaussian vectors in $`ℝ^N`$, and $`X=\frac12UY+\frac{\sqrt3}2Z`$. Take $`N`$ of the $`s_i`$ and $`N`$ of the $`t_j`$ such that the block avoids $`\Phi`$. Let $`\nu`$ be the law of the signs $`(\mathrm{sgn}\,X_i,\mathrm{sgn}\,Y_j)`$, lifted to $`G`$ by the Haar measure of the annihilator.

The coefficient of $`\nu`$ at $`\sum_{i\in I}s_i+\sum_{j\in J}t_j`$ is $`0`$ if exactly one of $`I,J`$ is empty. In all cases it is at most $`2^{-\max(|I|,|J|)}`$: the conditional expectation of $`\varphi(X)=\prod_{i\in I}\,\mathrm{sgn}\,X_i`$ for given $`Y`$ is $`(T\varphi)(UY)`$ with the Mehler operator $`T`$ of parameter $`\frac12`$, and $`\varphi`$ is odd in $`|I|`$ variables, so $`\|T\varphi\|_2\le2^{-|I|}`$; the roles of $`X`$ and $`Y`$ can be exchanged. For bounded $`|I|,|J|\ge1`$ the coefficient tends to $`0`$, because $`𝔼 X_iY_j=\frac12N^{-1/2}h_{ij}\to0`$. So $`\sup_{\chi\ne0}|\hat\nu(\chi)|\to0`$ for $`N\to\infty`$. But $`p=N^{-3/2}\sum h_{ij}(s_i+t_j)`$ has $`\|p\|_\infty\le1`$, and $`\int p\,d\nu=N^{1/2}\cdot\frac2\pi\arcsin(\frac12N^{-1/2})\ge\frac1\pi>\frac14`$. This contradicts Lemma 2.1 with $`c=\frac14`$.

## 6. Literature: what I opened

- *Bibliographic data* of all items, compared with Crossref and zbMATH Open: no error.
- *Open scans or PDFs:* [PS] pp. 83, 90, 91; [KM1] all pages; [HMP] pp. 191–192; [Ram], manuscript of 23 May 1995 (Proposition 3 and the text after Proposition 5: the quotations are exact); [MV], arXiv version 3; [B2] (Theorem and Lemma 1: the credits are correct); [Uy] (record and text; no mention of $`\widetilde A`$ or $`B_0`$).
- *Text in the index of a search engine:* [Bl] introduction; [GM] Chapter 13; [B1]; [KM2]; [PS0]; [P83]. The abstract of [GM, Chapter 12] is on the publisher's page.
- *Reviews:* Zbl 0565.43006 and Zbl 0625.43006, as quoted.
- *Not accessible to me:* the text of [GM, Chapter 12]; the text of [GH] and its index of open problems, so I cannot confirm the sentence on it in line 897; [Dr], [Ri], [Ch], Pisier's paper of 1981, López and Ross.

## 7. Readability and Provenance

An expert can read the paper from beginning to end without the notes. The outline in 1.4 is good, the quantifiers are explicit, and the limits of the results are stated in the abstract, in 1.6 and in Section 9. I found no unclear passage in the proofs. Nothing has to be deleted. If the paper is to be shorter, Appendix C, a second proof of Proposition 7.1, is the part that is not needed.

The section "Provenance" agrees with the four reports in every point that I could check. I cannot check the sentence that the author of the text derived every step again.

## 8. Limits of this audit

I read Sections 6 to 8 twice and the appendices once, as a reader; the verdicts on them are not the result of a line-by-line check. I read the other notes of the collection only in their statements. No human has checked this report. Some publishers' pages were not accessible, and I did not try to get around this.
