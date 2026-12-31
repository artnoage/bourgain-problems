*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-TILDE-PROBLEM-SHORT-PROOF.md`, the complete text. The verdict is VALID WITH MINOR FIXES: every proof is correct, and no mathematical statement changes. F1, F2, F3, O1 and O5 are carried out in the published notes, F2 with a small change of the wording. F4 concerns a sentence that is not published; its content stands in the dated remark in the head of `NOTE-TILDE-PROBLEM-ALL-GROUPS.md`. O2 and O3 need no change, and O4 is mentioned in the head of the note. The report also covers two files that are not published: a text for the problem sheet, which is not used, and a list of the credits that are completed in `NOTE-TILDE-PROBLEM-ALL-GROUPS.md` and `NOTE-TILDE-PROBLEM.md`. Section 4 contains second derivations of five steps and another end of the proof, written with knowledge of the text. The programs and their outputs are in `checks/tilde-short-proof/`. sha256 of the original report: 9a39d5125a63e8c1204c0c856a4175943adabd50e32466ddd9fd19f29d5b0dfa.*

# Audit of `NOTE-TILDE-PROBLEM-SHORT-PROOF.md`

31 December 2026. Written by an AI agent (Grok Bot using Grok Build). This report is not refereed, and no human has checked it.

**Object.** The complete note, and two files that go with it (added for the publication: these two files are not published; the first one is a text for the problem sheet, which is not used, the second one a list of the credits that are completed in two published notes):

* `NOTE-TILDE-PROBLEM-SHORT-PROOF.md`, sha256 bbf6321b313a0d2556a032874c5bf35b10254e737093ed5594f52499e558543d
* `SHEET-TILDE-PROBLEM-SHORT-PROOF.md`, sha256 0c00a62305d265324d6180f82eb190d56ed99441f6dff8e3ec7fecb7635686b8
* `CORRECTIONS-2.md`, sha256 9fc8653411a520b12f778f25add7e62cf2aa77e95222b612df3167ddf3f974c8

[T] is `NOTE-TILDE-PROBLEM-ALL-GROUPS.md`, sha256 1a085d8c1fdaebd39eb2a533eef148dbe30444fa04435ff72c674bd48f32f650.

**Independence.** I had no part in finding or writing this proof. I am not independent of the circle of texts: I wrote report C on [T] (Sections 6 to 9 there) and the first audit of the paper on the first proof. Remark 5 in Section 7 of [T] and part 1 of `CORRECTIONS-2.md` go back to these reports. The author told me that two agents had checked earlier versions of the note; I did not look for their reports. The second derivations in Section 4 were written with knowledge of the text. They are not blind reconstructions.

## 1. Verdict

**The whole: VALID WITH MINOR FIXES.** Every proof is correct. I found no gap, no constant that is used before it is chosen, and no hidden assumption. The four findings concern the comparison in Remark 1, one reference and two sentences of `CORRECTIONS-2.md`. No mathematical statement changes.

| Part | Verdict |
|---|---|
| Section 1, estimate (1.1) | VALID |
| Lemma 1 | VALID |
| Lemma 2, Steps 1 to 4 and (3.7) | VALID |
| Lemma 3 | VALID |
| Proposition 4 | VALID |
| Corollary 5 (a), (b) | VALID |
| Theorem P: the quotation and its use | VALID |
| Theorem (Section 5) | VALID |
| Lemma 6 | VALID |
| (6.1) and Section 6 | VALID |
| Remark 1 | VALID WITH MINOR FIXES (F1) |
| Remarks 2, 3, 4 and 5 | VALID |
| Section 8, sources | VALID WITH MINOR FIXES (F2) |
| Paragraph "Origin" | history of the text; cannot be checked from the files; no contradiction found |
| `SHEET-TILDE-PROBLEM-SHORT-PROOF.md` | VALID |
| `CORRECTIONS-2.md` | VALID WITH MINOR FIXES (F3, F4) |

## 2. Findings

**F1 (Section 7, Remark 1; minor).** "Theorem 2 of [T] is not needed either; it is replaced by (4.2)." This is true, but in a list of differences it reads as if the first proof needed Theorem 2. The first proof uses it for the quadratic bound (7.1), but it does not need it: by Remark 5 in Section 7 of [T] this bound also follows from the trivial bound $`f(m)\le3^m`$, inserted once into the recursion (7.2); here (4.2) follows from (4.1) and (1.1) in the same way. So this is a common point, not a difference. Two further small steps are common and are missing in the list of common parts: the count (1.1) by Parseval's identity (Lemma 7 (c) of [T]), and the passage from a covering by balls to the measure of a ball around 0 (Corollary 6 of [T]). All three steps are correct, so the purpose of the list is hardly affected.

Corrected text for the sentence: "Theorem 2 of [T] is needed in neither proof: (4.2) follows from (4.1) and (1.1) in the same way as (7.1) of [T] follows from (7.2) there and the trivial bound $`f(m)\le3^m`$, see Remark 5 in Section 7 of [T]." Insert in the list of common parts, after "and the comparison of volumes (Step 4);": "the count (1.1); the passage from a covering by balls to the measure of a ball with the centre 0;".

**F2 (Section 8, item [T]; minor).** "version 2, 31 December 2026": the file has no version number. It says "Written on 30 December 2026" and "Added on 31 December 2026", and it changes again when `CORRECTIONS-2.md` is applied. Corrected text: "[T] `NOTE-TILDE-PROBLEM-ALL-GROUPS.md` (same folder), written on 30 December 2026, with an addition of 31 December 2026 at its head."

**F3 (`CORRECTIONS-2.md`, part 2, the new item for Section 11 of [T]; minor).** "In the proof (p. 13 there) a function *P* … is used" says that *P* occurs in the proof of Theorem 3.4. In arXiv:0902.2625v1 this theorem is quoted without proof; p. 11 refers for a proof to an exercise in the book of Li and Queffélec. The function *P* is on p. 13 in the proof of Theorem 3.5, the extension to *p*-stable variables, and it is quoted there from the thesis of Rodríguez-Piazza (Lema 1.2) and from that book (p. 513). `NOTE-QUASI-INDEPENDENT-SUBSETS-OF-PROPORTIONAL-RANK.md` describes this correctly in Section 1.

Corrected text: "In the proof of Theorem 3.5 there, which extends the theorem to *p*-stable variables, a function $`P`$ with $`\|P\|_1=1`$, $`\hat P\ge1/(4e)`$ on $`A`$ and $`\log_2\|P\|_\infty\le5e\,q(A)`$ is used (p. 13, quoted from the thesis of L. Rodríguez-Piazza, Sevilla 1991, Lema 1.2); it is a relative of the kernel of Lemma 7."

**F4 (`CORRECTIONS-2.md`, part 1, second paragraph; minor).** "The notes name only the first and the third." This is right for Section 11 of the first note and for Section 9 of the second. But the paragraph that was added at the head of the first note on 31 December 2026 names the convolution step and Lemma 11 of Bourgain already. Corrected text: "Section 11 of the first note and Section 9 of the second name only the first and the third; the paragraph added at the head of the first note on 31 December 2026 names the second one already."

**Optional.** None of these is an error.

* O1. Lemma 3 is, for abelian groups, close to the $`L^2`$-almost-periodicity of convolutions of E. Croot and O. Sisask, *A probabilistic technique for finding almost-periods of convolutions*, arXiv:1003.2978v2 (Corollary 1.2 on p. 3 for sets in finite groups; Section 9.1 on p. 24 for functions). Take there the convolution of $`V`$ with $`f=|𝒜|^{-1/2}\sum_{\chi\in𝒜}\chi`$; then $`\|f*V-\tau_y(f*V)\|_2\ge\eta\,\rho_{𝒜}(y,0)`$. The derivation 4.4 below is their sampling argument. The note claims no novelty for Lemma 3, so this is only an additional reference.
* O2. The Summary could name R. C. Blei, who asked the question in 1974 for all discrete abelian groups and answered it for a class of sets. This is in Sections 10 and 11 of [T], to which the note refers.
* O3. Sheet: "the left side of (1)" refers to an item that is printed as "1."; better "the left side in item 1". "$`C_A`$" is not defined there; better "every trigonometric polynomial $`p`$ with spectrum in $`A`$ and $`\|p\|_\infty\le1`$".
* O4. Steps 1 and 3 of Lemma 2 and the proof of (3.7) can be shortened, see 4.1 to 4.3.
* O5. `CORRECTIONS-2.md`, last sentence of the new item for Section 11 of [T]: Theorem 2 of `NOTE-QUASI-INDEPENDENT-SUBSETS-OF-PROPORTIONAL-RANK.md` is stated for coefficients that are uniformly distributed on the unit circle. The Gaussian form for equal coefficients follows from it with Lemma 2.1 (b) there, because $`q(F')\le q(A)`$ for $`F'\subset A`$; so "Theorem 2 and Lemma 2.1 (b)" would be exact. By the remark at the end of Section 2 there the same proof also covers general coefficients.

## 3. Details

**(a) Lemma 1.** In each step $`m_J,\delta_{J+1},\Phi_{J+1},\Psi_{J+1}`$ depend only on what was constructed before; then $`F_{J+1},p,g`$ and $`u`$ are chosen. $`\delta_{J+1}\le\frac{c}{16}\cdot\frac87<1`$. In (2.1) the term with $`\psi=\chi`$ is $`\hat G_J(\chi)\hat g_u(0)=\hat G_J(\chi)`$ and drops out. For the other $`\psi`$ we have $`\chi-\psi\in(R+\Psi_{J+1})\setminus\{0\}`$, where $`\hat g`$ is small. The sum of the errors in the integrals $`\int p_jG_J\,dx`$, $`J\ge j\ge1`$, is at most $`c/16`$. The uniform limit on *R* of functions with finite support is in $`c_0(R)`$. A weak-star cluster point exists for every compact *G*, and its coefficients on *R* are the limits; so *G* need not be metrizable. For finite $`\Lambda`$ the lemma is trivial with $`\Phi=\Lambda`$.

An observation: if $`c<1`$, then $`0\notin\Lambda\setminus\Phi`$ automatically, because $`p=1`$ and $`\nu=dx`$ would give $`1\le c`$. So "a finite subset of $`\Lambda\setminus\Phi`$" in the sheet is correct, and $`\gamma\ne0`$ holds automatically in the parenthesis of Remark 2.

**(b) Lemma 2.**

* *Step 1.* *S* may be infinite: the conditions define closed subsets of the compact set of probability measures. $`S_0`$ may be empty and may depend on *p*; both are harmless. Sion's theorem is applied to a compact convex set and to $`ℂ^{S_0}`$; *L* is affine and continuous in the first variable, convex and continuous in the second. The maximum over *G* is at least 0 because $`0\notin A`$ and $`0\notin S`$.
* *Step 2.* $`\overline\chi*V=\hat V(-\chi)\,\overline\chi`$, and $`|\hat V(-\chi)|=|\hat V(\chi)|\le\delta/2`$ for $`\chi\in S\setminus S'`$.
* *Step 3.* $`𝒵`$ has at most $`4|S'|+1`$ elements, so there are at most $`\binom{4|S'|+k}k`$ multisets. $`𝒢`$ depends only on $`S',\delta,k`$ and not on *p*; this is needed in (3.6) and it is true. Hoeffding's exponent is $`\frac{2k^2c_1^2}{k(2\beta)^2}=\frac{k\delta^2}{16}`$, and $`2\beta\cdot\frac\delta6=\frac{2\sqrt2}3c_1<c_1`$. The set *E* depends on *p*, but only the function $`g'\in𝒢`$ is used afterwards.
* *Step 4.* *T* is a complex diagonal map, so its real determinant is $`\prod|\hat V(\gamma)|^2\ge4^{-n}`$. $`K_0\subset\frac12e^{-2}ℬ`$, so $`\mathrm{vol}\,K_0\le4^{-n}e^{-4n}\,\mathrm{vol}\,ℬ`$. Therefore $`e^{4n}\le|𝒢|^4`$.
* *(3.7).* $`\tau_y`$ is an orthogonal map; $`S'`$ is finite and does not contain 0, so averages over suitable translations make all $`g_j*V`$ uniformly small; the Brunn–Minkowski inequality is applied to nonempty compact sets.

**(c) Lemma 3.** $`Y_y=\mathrm{Re}\sum_\chi\zeta_\chi\overline{\hat V(\chi)}\chi(y)`$, which gives the formula for the increments. For every *x* the variable $`f(x)`$ has the distribution $`N(0,|𝒜|)`$, because $`|\chi(x)|=1`$. The entropy inequality holds for all *y* at once, so it bounds the expectation of the supremum. Sudakov's inequality is applied to finitely many points with positive distances, so a pseudometric is enough. One can take $`C_0=2/\kappa_0^2`$.

**(d) Proposition 4.** $`C_2,C_3=a,C_4`$ depend only on $`\delta`$; *D* depends on these numbers, on $`|\Phi|`$ and on $`|\Psi|`$, and not on *t* or *V*. $`F(t)\le4e^t`$, and *F* has integer values; so the maximum is attained. (4.2) uses only (4.1) and (1.1), so there is no circle. In Step 2 $`\log26<4\le4t`$ and $`2\pi/26<\frac14`$. The translation by a point of the intersection doubles the radius $`\frac18`$. The mean over *L* of $`|\lambda(x)-1|^2`$ is at most $`\frac2{16}+\frac2{16}`$ on *U*, and by Markov's inequality fewer than $`\frac14|L|`$ elements have $`1-\mathrm{Re}\int\lambda V'\,dx>\frac12`$. The set $`S'`$ is covered by the sets $`\psi-L_\psi`$ and by at most $`|\Psi|(|\Phi|+1)`$ further elements. In Step 3 the growth $`a^{3i}`$ contradicts $`C_4a^{2i}t_0^2`$, and a number *D* with (4.3) exists, since the right side of (4.3) grows only logarithmically in *z*.

**(e) Corollary 5 and Theorem P.** Both parts of the corollary are correct, also for $`|A|\le D`$ in (a). The quotation of Theorem P agrees with the Proposition on p. 88 of Pisier's announcement, which assumes, as Theorem 1 there, that the set does not contain 0. The note has $`0\notin\Lambda'`$ and uses $`\varrho=\frac12<1`$, $`\alpha=\log_2(3/2)/D>0`$; the case $`A=\emptyset`$ is trivial.

**(f) Section 6.** Order of the choices: $`D\to\theta\to\varepsilon=\theta/10\to r`$. In Lemma 6 $`K\ge e^{3N/(8D)}`$, the distances are at least $`b\sqrt N/4`$, *H* is convex and even in each variable and therefore nondecreasing on $`[0,\infty)^B`$, and *M* depends only on *D*. The suprema over *W* are measurable, because they depend only on the image of *W* in $`𝕋^B`$ and are continuous in $`\omega`$. The lemma is applied to $`Q_j`$ and $`W_j`$, where $`n_j\ge2D`$ and $`|W_j|\ge e^{-3n_j/(8D)}`$ by the choice of *r*. The points $`x_j`$ take only finitely many values, and they are Borel functions of $`\omega^{(1)},\dots,\omega^{(j)}`$, because $`v_j`$ is the first maximal point in a finite enumeration; so the conditional expectation is justified. In the chain $`v_i\in W_i`$ controls all $`Q_j`$ with $`j<i`$, as needed. Theorem R of [T] assumes a finite set without 0 and has the constant $`4\varrho^{-4}`$; it is used with $`\varrho=1/C_5`$. I also read its proof again; it is correct.

**(g) Section 7.**

* *Remark 1:* see F1. The rest of the comparison agrees with [T].
* *Remark 2:* (7.1) is correct. At least half of $`A'`$ has $`|\hat V|\ge\frac12`$, because the mean of $`1-\mathrm{Re}\,\gamma(x)`$ over $`A'`$ is at most $`\frac18|A|/|A'|\le\frac14`$. The equivalence is correct: if every set with (S) is a Sidon set, then it has (T), and the exponent is 1; conversely, for $`|A|\ge3C`$ the exponent 1 gives $`\log(1/|U|)\ge\frac{2|A|}{3C}\ge\frac{3|A|}{4D}`$ with $`D=\frac32C`$, and Section 6 uses only this. The example agrees with the supplement on the limit of the method: $`64\cdot3=192`$, the coefficients with $`|\hat V|\le\delta/2`$ contribute at most $`\frac{\delta^2}4`$ to a mean that is at least $`\frac1{576}`$, and $`\frac1{576}>\frac{c_1^2}4`$. The bound of Lemma 2 increases with *k*, since its derivative is $`\frac1{1+u}+\log(1+u)`$ with $`u=4|S'|/k`$.
* *Remark 3:* correct. In the direct proof of the necessity take $`q=\max(2,t)`$ and for *p* a sum with unimodular coefficients over the set in question.
* *Remark 4:* correct. The statement is contained in Remark 4 of [T], as the note says, because $`c_1<c_*`$.
* *Remark 5:* correct. If at most $`\tau|A|\le\frac12|A|`$ elements are exceptional, the condition is used for a subset with at least $`\frac12|A|`$ elements. I carried out the change of the constants in Section 6: for $`|W|\ge2^{-\alpha N/8}`$ one gets $`K\ge2^{\alpha N/8}`$ and distances of at least $`\frac12b\eta\sqrt N`$, and one can take all levels with at least one element. So the note, with Theorem R of [T], contains a proof of Theorem P.

**(h) Credits.** See Section 6. As far as open sources allow, the statements of the note and of `CORRECTIONS-2.md` on the work of Bourgain, Pisier, Rider and Rodríguez-Piazza are true, apart from the inaccuracies F3 and F4. The OLD passages of `CORRECTIONS-2.md` occur exactly once in the two files, the new passages fit into their context, and the deduction of Proposition 5 of [T] with $`H(\eta)=C\eta^{-2}`$ is correct. "Even with a better constant" is right, because Section 3.5 of [T] has an additional factor that grows for $`\eta\to0`$. I found no earlier proof of the Theorem which the text should name.

**(i) Sheet.** Item 1 is Proposition 4 with $`t=\max(1,\log\|V\|_\infty)`$, item 2 is Corollary 5 (a) with Theorem P. The estimate $`|A|\le Ct\log(2+|S'|/t)`$ is Lemma 2 with $`t\le k\le C_2t`$, and the trivial bound $`4e^t`$ closes the estimate through (4.2). The last sentence is (7.1). The LaTeX text compiles without warnings with `amsmath` and `amssymb` only.

## 4. Second derivations

The steps that I consider most critical are Step 3 of Lemma 2, (3.7), and the change of the level, which rests on Lemma 3. I give second derivations of these and of two easier steps, the duality and the recursion. An error in the duality, in (3.7) or in the recursion would also affect the first proof. Notation as in the note.

**4.1. Step 1 of Lemma 2 by the Hahn–Banach theorem.** Let $`𝒟`$ be the set of all real $`f\in C(G)`$ for which there is a finitely supported family $`a=(a_\chi)_{\chi\in S}`$ with $`\max_G(f-\mathrm{Re}\,g_a)+\delta\sum|a_\chi|\le2c_1`$. It is convex, and it contains all *f* with $`\max f\le2c_1`$; so it has interior points. Suppose $`\mathrm{Re}\,p\notin𝒟`$. Then there is a real measure $`\sigma\ne0`$ with $`\int f\,d\sigma\le\int\mathrm{Re}\,p\,d\sigma`$ for all $`f\in𝒟`$. With $`f=-Mh`$, $`h\ge0`$, $`M\to\infty`$, we get $`\sigma\ge0`$, and we may assume $`\sigma(G)=1`$. With $`f=2c_1-\delta s+\mathrm{Re}(s\zeta\overline\chi)`$, $`\chi\in S`$, $`s\ge0`$, $`|\zeta|=1`$, $`\zeta\hat\sigma(\chi)=|\hat\sigma(\chi)|`$, we get $`2c_1+s(|\hat\sigma(\chi)|-\delta)\le\mathrm{Re}\int p\,d\sigma`$ for all $`s\ge0`$. So $`|\hat\sigma|\le\delta`$ on *S* and $`\mathrm{Re}\int p\,d\sigma\ge2c_1`$, against (3.1). Hence $`\mathrm{Re}\,p\in𝒟`$, and (3.2) follows, because the maximum is at least 0. Neither Sion's theorem nor a finite set $`S_0`$ is needed.

**4.2. Step 3 of Lemma 2 without the exceptional set.** Let $`g'=\frac1k\sum_lZ_l`$ be the random function of the note and $`u=\mathrm{Re}(g_{S'}-g')`$. For $`\lambda>0`$ and fixed *x* Hoeffding's lemma, applied to the variables $`\mathrm{Re}\,Z_l(x)\in[-\beta,\beta]`$, gives $`𝔼\,e^{\lambda u(x)}\le e^{\lambda^2\beta^2/(2k)}`$. So there is $`g'\in𝒢`$ with $`\int e^{\lambda u}dx\le e^{\lambda^2\beta^2/(2k)}`$. By the entropy inequality from the proof of Lemma 3, for every $`x\in G`$,

$`\lambda\int u(x-y)V(y)\,dy\le\int V\log V\,dy+\log\int e^{\lambda u}\,dy\le t+\frac{\lambda^2\beta^2}{2k}`$.

For $`t>0`$ and $`\lambda=\sqrt{2kt}/\beta`$ this is $`\mathrm{Re}((g_{S'}-g')*V)\le\beta\sqrt{2t/k}=\frac{4c_1}\delta\sqrt{t/k}`$ on *G*, and this is at most $`2c_1`$ for $`k\ge4t/\delta^2`$. (For $`t=0`$ we have $`V=1`$ and $`S'=\emptyset`$.) So (3.5) holds, and Lemma 2 is true for every integer $`k\ge\max(1,4\delta^{-2}t)`$. This confirms the second half of Step 3, the part of Lemma 2 that is new in comparison with the first proof.

**4.3. (3.7) without a limit.** For $`𝐠=(g_0,\dots,g_3)`$ with $`g_j\in\mathrm{span}\{\overline\chi:\chi\in S'\}`$ let $`K(𝐠)`$ be defined as in the note. The conditions are affine in $`(𝐠,h)`$; so $`\sum\lambda_iK(𝐠_i)\subset K(\sum\lambda_i𝐠_i)`$ for convex combinations. Moreover $`K(\tau_y𝐠)=\tau_yK(𝐠)`$ has the same volume as $`K(𝐠)`$. Since $`0\notin S'`$, $`\int_G\tau_y𝐠\,dy=0`$. The orbit $`\{\tau_y𝐠:y\in G\}`$ is a compact subset of a finite-dimensional space, so its barycentre 0 is a finite convex combination $`\sum\lambda_i\tau_{y_i}𝐠`$. If $`K(𝐠)\ne\emptyset`$, the Brunn–Minkowski inequality gives $`(\mathrm{vol}\,K_0)^{1/2n}\ge\sum\lambda_i(\mathrm{vol}\,K(\tau_{y_i}𝐠))^{1/2n}=(\mathrm{vol}\,K(𝐠))^{1/2n}`$.

**4.4. Lemma 3 for $`t\ge1`$ without Gaussian variables.** Let $`\rho_{𝒜}(y_i,y_j)>\rho`$ for $`1\le i<j\le N`$. Let $`e(z)=|𝒜|^{-1/2}(\overline{\chi(z)})_{\chi\in𝒜}`$, a unit vector, and $`w_i=\int e(z)V(z-y_i)\,dz`$. The coordinates of $`w_i`$ are $`|𝒜|^{-1/2}\,\overline{\chi(y_i)}\,\hat V(\chi)`$, so $`\|w_i-w_j\|\ge\eta\,\rho_{𝒜}(y_i,y_j)>\eta\rho`$. Let $`m=\lceil16/(\eta\rho)^2\rceil`$ and $`n=\lceil8e^tm\rceil`$, and let $`x_1,\dots,x_n`$ be independent with distribution $`dx`$. For fixed *i* accept $`x_l`$ with probability $`e^{-t}V(x_l-y_i)\le1`$, independently. The accepted points are independent with density $`V(\cdot-y_i)`$, and their number has mean at least $`8m`$; by Chebyshev's inequality it is at least *m* with probability $`\ge\frac34`$. The mean of *e* over the first *m* accepted points (continue the sequence $`x_1,x_2,\dots`$ if necessary) has distance at most $`2/\sqrt m\le\frac12\eta\rho`$ from $`w_i`$ with probability $`\ge\frac34`$. So with probability $`\ge\frac12`$ the points $`x_1,\dots,x_n`$ are good for *i*: some *m* of them have a mean of *e* with this distance from $`w_i`$. Fix $`x_1,\dots,x_n`$ such that they are good for at least $`N/2`$ indices. Different good indices have different sets of *m* points. Hence $`\frac N2\le\binom nm\le(9e\cdot e^t)^m`$, and $`\log N\le73\,t/(\eta\rho)^2`$ for $`t\ge1`$, because $`\eta\rho\le1`$ in Lemma 3. The case $`t\ge1`$ is the only one that is used in Proposition 4.

**4.5. Step 3 of Proposition 4 directly.** Let $`z_i=F(a^it_0)/(a^it_0)`$ and $`\varphi(z)=C_2\log\bigl(e(1+4|\Psi|(\tfrac43az+|\Phi|+1))\bigr)`$. By (4.1) and Step 2 $`z_i\le\varphi(z_{i+1})`$, and $`z_i\le C_4a^it_0`$ by (4.2). $`\varphi`$ is increasing and concave with $`\varphi(0)>0`$, and $`\varphi(z)/z\to0`$ for $`z\to\infty`$; so it has exactly one fixed point $`z^*>0`$, and $`(\varphi(z)-z^*)^+\le\kappa\,(z-z^*)^+`$ with $`\kappa=\varphi'(z^*)<1`$. From $`z_{i-1}\le\varphi(C_4a^it_0)\le C(1+i)`$ with *C* independent of *i* we get $`(z_0-z^*)^+\le\kappa^{i-1}C(1+i)\to0`$ for $`i\to\infty`$. So $`F(t_0)\le z^*t_0`$ for all $`t_0\ge1`$, and one can take $`D=\max(1,z^*)`$.

**4.6. A third ending.** Lemma 3 with $`𝒜=\{\lambda\in\Lambda':|\hat V(\lambda)|\ge\eta\}`$ and $`\rho=\frac14`$, the averaging argument of Step 2, and Proposition 4 give $`|\{\lambda\in\Lambda':|\hat V(\lambda)|\ge\eta\}|\le C_6D\,t/\eta^2`$ for $`0<\eta\le1`$, $`t\ge1`$, with an absolute constant $`C_6`$. Let $`A\subset\Lambda'`$ have *n* elements, let $`|a_\gamma|\le1`$, $`p=\sum_{\gamma\in A}a_\gamma\gamma`$, $`s>0`$, $`U=\{\mathrm{Re}\,p>s\}`$, $`|U|>0`$, $`V=1_U/|U|`$ and $`t=\max(1,\log(1/|U|))`$. If $`v_1\ge\dots\ge v_n`$ are the numbers $`|\hat V(\gamma)|`$, $`\gamma\in A`$, then $`v_j\le(C_6Dt/j)^{1/2}`$, so $`s<\mathrm{Re}\int pV\,dx\le\sum_jv_j\le2(C_6Dtn)^{1/2}`$. Hence $`|\{\mathrm{Re}\,p>s\}|\le e\cdot\exp\bigl(-s^2/(4C_6Dn)\bigr)`$, and $`\|p\|_{\psi_2}\le C(Dn)^{1/2}`$. According to the review Zbl 0539.43004 of Pisier's paper a set is a Sidon set if and only if $`\|\sum_{\gamma\in A}\gamma\|_{\psi_2}\le C|A|^{1/2}`$ for all its finite subsets *A*, with a constant *C*. So the proof can also be finished with this criterion in place of Theorem P. I use it only as a check.

## 5. Attempts to break the statements

* *Lemma 2 for a finite group.* Let $`\Gamma`$ have $`2^m`$ elements, all of order at most 2, $`m\ge2`$ even, and let $`V=2^m1_{\{0\}}`$, $`A=S=\Gamma\setminus\{0\}`$. Then $`\hat V=1`$, $`t=m\log2`$ and $`|A|=2^m-1`$. Let $`f:G\to\{1,-1\}`$ have $`|\hat f|=2^{-m/2}`$ on $`\Gamma`$ (a bent function), $`p=f-\hat f(0)`$ and $`\nu=(1+3c_1p)\,dx`$. Then $`|\hat\nu|=3c_12^{-m/2}`$ on *S*, and $`\int p\,d\nu>c_1\|p\|_\infty`$. So (3.1) forces $`\delta<3c_12^{-m/2}`$, and then every admissible *k* is larger than $`m2^m`$ and hence larger than $`|A|`$: no contradiction.
* *Proposition 4 for an independent set in characteristic 2.* If *A* has *n* elements and $`|\hat V|\ge\frac12`$ on *A*, then $`t\ge n(\log2-h(\frac14))`$ with $`h(x)=-x\log x-(1-x)\log(1-x)`$, by superadditivity of the relative entropy, and this is sharp for large *n*. So the best constant for such sets is 7.645 (rounded): linear growth, as the proposition says.
* *Degenerate cases.* $`V=1`$; $`S'=\emptyset`$ (then $`|𝒢|=1`$, and the proof of Lemma 2 gives $`n\le\log|𝒢|=0`$; this also follows directly from (3.1) with $`\nu=V\,dx`$); $`𝒜=\{0\}`$; $`|A|\le D`$; no level with $`2D`$ elements ($`s=0`$); finite $`\Lambda`$; $`0\in\Lambda`$. All consistent.

*Numerical tests* (`checks/tilde-short-proof/`; floating point except where stated; they are not proofs):

* constants of Lemma 2, Proposition 4 and Remark 2: exact with sympy, or with interval arithmetic;
* Step 1 of Lemma 2 for a group with 32 elements, both sides of the minimax identity by linear programming: 40 random cases, agreement up to rounding, the maximum over *G* never negative;
* (3.7) for $`|A|=1,2,3`$ in cyclic groups, volumes of the polytopes computed with Qhull: 590 random cases, largest quotient of the volumes 0.9989;
* the approximation in Step 3 of Lemma 2 for the *k* of the note and for the *k* of 4.2: 53 cases;
* Lemma 3, upper bound: $`𝔼\sup Y\le0.78\,(2t|𝒜|)^{1/2}`$ in 20 cases;
* Step 2 of Proposition 4: 300 cases with all points of *U*, no violation;
* the independent set above for *n* up to 3000 with integer arithmetic: $`n/t=7.57`$ for $`n=3000`$;
* the selection of the levels in Section 6: 3000 random cases; the choice of $`\tau`$ in Remark 5 with integer arithmetic; the second paragraph of Remark 2 in groups with 128 and 256 elements; the recursion;
* two statements of this report: the first example above for *m* = 2, 4, 6, 8, and the constant 73 in 4.4.

All 725 formulas of the note compile, and every equation number that is used exists.

## 6. Sources

*Opened and compared.*

* G. Pisier, Bull. Amer. Math. Soc. (N.S.) 8 (1983), 87–89, as text in the index of a search engine. Theorem 1 on p. 88 is for sets not containing 0. The Proposition says that its conditions are also equivalent to (v) and to a further condition (vi); it is introduced as a result "which is proved in [5]", and [5] is the paper in the Torino and Milano proceedings. The statements of the note are right.
* The review Zbl 0539.43004 by B. B. Wells jun.: title, pages and condition (v) as stated in the note; it also contains the criterion used in 4.6.
* P. Lefèvre, D. Li, H. Queffélec, L. Rodríguez-Piazza, arXiv:0902.2625v1: Theorem 3.4 on p. 10, with the attribution to Rodríguez-Piazza; p. 11; proof of Theorem 3.5 on p. 13. See F3. The inequality fails for $`A=\{0\}`$, so "$`A\subset\Gamma\setminus\{0\}`$" in `CORRECTIONS-2.md` is right.
* J. Bourgain, preprint IHES/M/85/11, as partly garbled text in the index of a search engine: Propositions 11 and 16, Lemmas 11 and 12. The proof of Lemma 12 is there "obtained with the same idea as explained in Proposition 11", and that proposition contains "an entropy argument" for the unit ball. The three counterparts named in Section 8 of the note are there. I found no comparison of volumes like Step 4 in this text.
* E. Croot and O. Sisask, arXiv:1003.2978v2, for O1.

*Not read:* Pisier's papers of 1981 and 1983 (Torino and Milano), the note of Rodríguez-Piazza of 1987 and his thesis, the book of Li and Queffélec, Rider's paper. For their contents I rely on the sources above.

*Search for an earlier proof of the Theorem* (web search, zbMATH Open, arXiv): none found. The partial results that I know, by Blei (1974) and Bourgain (1984/85), are described in Section 11 of [T]. A technical report by M. A. Robdera, *On the Pigno-Saeki Property and Subsets of Discrete Abelian Groups*, is known to me by its title only.

## 7. Limits

* I checked the mathematics line by line, in three separate passes, and with the tests above. There is no formal verification.
* Well-known theorems (Sion, Hoeffding, Brunn–Minkowski, Sudakov, Hahn–Banach, Rudin) were used as such; I checked only their hypotheses at the places where they are used.
* The constants are not explicit: $`\delta,\Phi,\Psi`$ come from a proof by contradiction. The note does not claim more.
* The paragraph "Origin" and the statements in it on other agents cannot be checked from the files.
* The note does not treat the question whether $`A(\Lambda)=B_0(\Lambda)`$ implies the Sidon property, and this report says nothing about it.

## 8. Files

The programs `tests1.py`, `tests2.py`, `tests3.py` and their outputs `results1.txt`, `results2.txt`, `results3.txt` are in `checks/tilde-short-proof/`.
