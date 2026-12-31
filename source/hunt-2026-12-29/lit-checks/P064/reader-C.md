# P064, reader C: report on hexagon:2612.12324v1, Sections 1 and 6, the question and the literature

*Display version of 31 December 2026: the formulas are written in the form that GitHub shows without damage. The content is unchanged.*

*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026: one of three reports on the preprint hexagon:2612.12324v1 of Z. Wang; the summary is in [P064.md](../P064.md). No human has checked it. The programs named in it are in the folder [programs/C](programs/C). References to internal files are removed or replaced by the text of the notes of this reader; the mathematical text is unchanged. This report was written before the reports of readers A and B were known, so its verdicts have the condition that "parts A and B" are positive. They are positive, and in the form that finding F5 asks for. Section 7 is a proposal; the text in use is in the table of the [main README](../../../../README.md). sha256 of the original report: 0c7727cd12aeed6d5b58e38979ee71483c22f975771abe4ac5af76626989eb84.*

Reader C, 31 December 2026.

"Paper 1" is Ziming Wang, hexagon:2612.12324v1. "Paper 2" is Ziming Wang, hexagon:2612.12200v1. Both are of 30 December 2026. "l." means a line of the TeX file. "Part A" and "part B" are the checks of Sections 2-3 and 4-5 of paper 1 by two other readers; I have not seen their reports. I take Proposition 2.1 (part A) and Corollary 5.3 (part B) of paper 1 as given.

## 1. Verdicts

| Statement | Verdict |
|---|---|
| Paper 1, Theorem 1.2 (remainder estimate) | CORRECT, given Proposition 2.1 and Corollary 5.3 |
| Paper 1, Theorem 1.1 (one set for all $`\theta`$ and all $`P`$; uniform decay) | CORRECT, given the same two results and Bourgain 1989, Theorem 1 |
| Paper 1, the other statements of Section 1 | CORRECT |
| Paper 2, Theorems 1.1, 1.2, 1.3 | CORRECT, given the cited theorems in Section 5 below |
| arXiv:2601.10459v3, abstract and Theorem 1.2 (primes) | statement and status read, see F2; proof not checked |
| P064 for squares and all integer-valued polynomials | CONFIRMED-SOLVED, if parts A and B are positive |
| P064 as a whole, with the primes | CONFIRMED-SOLVED-CONDITIONAL, if parts A and B are positive; the named input is arXiv:2601.10459v3 |

I found no gap and no error in the proofs of my part. If parts A and B are positive, the rule of the collection allows the yellow disk: this project has then checked the proof for polynomials, and six human authors stand behind a complete written proof for the primes.

## 2. Findings

**F1. Human responsibility (serious for the catalogue, not for the mathematics).** The Hexagon records of both papers say: "A human contributor has checked and understood some of the contribution." The TeX files (paper 1, l. 2151-2152; paper 2, l. 1127-1128) say that Codex helped to develop, check and write the arguments and that the author "takes full responsibility". By the rules of this collection the grade "some" is not enough. *Repair:* the disk must rest on the check by this project, so it needs positive results of parts A and B too.

**F2. The primes rest on another preprint (serious for the wording).** The primes belong to the question, because they are the subject of Bourgain's 1988 paper. The papers of Wang do not treat them. The only source is arXiv:2601.10459v3 (9 July 2026, no journal reference), and this project has not checked its proof. Also, its Theorem 1.2 has a misprint. The weight is printed as $`\phi(p_n)`$ with a 1-periodic $`\phi`$; this is the constant $`\phi(0)`$, because $`p_n`$ is an integer. The weight $`\phi(p_n\theta)`$ for all $`\theta`$ is meant; the abstract and Section 4 have it. *Repair:* say in the catalogue that the proof for the primes is not checked, and cite the abstract together with Theorem 1.2.

**F3. Scope (moderate).** Other arithmetic sets are not covered, for example $`\lbrace [p(n)]\rbrace`$ with a real polynomial $`p`$; paper 1 says so itself (l. 140-141). The case $`p=1`$ is not a gap: Bourgain asks about bounded $`f`$, and in $`L^1`$ the statement is false for squares (Section 3).

**F4. A quotation in the sheet concerns another problem (small).** "What remains" quotes Becker, Jamneshan and Thiele, arXiv:2601.03999v3, Section 1.4.4, on "the quadratic Carleson theorem on the integers", and "Most recent source confirming openness" uses it again. That problem has a quadratic phase and the ordinary times $`n`$, not the times $`n^2`$. It is also claimed since 27 December 2026 (Fragkos and Krause, arXiv:2612.43915v1, Corollary 1.10). *Repair:* remove it in both places; new text is in Section 7.

**F5. What parts A and B must confirm (interface, no error).**
- Proposition 2.1 (l. 243-252) must count only points $`x`$ with $`a(x)\ne0`$, and it must hold for every choice of the $`\theta_x`$, with $`K=\exp(C(1+\log(2/\delta))^C)`$ and $`C`$ independent of $`N,\delta,f,a,J,\theta_x`$. Without the words "a(x) ≠ 0" step 9 below fails. The size of $`K`$ is not delicate: $`K\le N^{b/3}`$ would be enough.
- Corollary 5.3 (l. 1748-1765) must have the supremum over $`\theta`$ and $`N`$ inside the norm. For Theorem 1.1 any $`\omega\le20d`$ and any $`\sigma>0`$ would do. Only the statement of Theorem 1.2 on $`E_{N,\sqrt N}`$ for squares needs $`\omega\le4`$.

So a small change of constants in parts A or B would not hurt Theorem 1.1.

**F6. Two remarks (no repair needed).** (a) Estimate (6.1) does not depend on Sections 4-5: the classical bound $`\lvert\Gamma_P(a/q)\rvert\lesssim q^{-1/d+\epsilon}`$ is enough, because $`1/(8(d-1))<1/d`$. (b) In paper 2 the passage to the exponent $`p=1`$ (l. 297-354) is correct but not needed, because Theorem 6.1 of [KMPWW] allows $`p=1`$ with $`p_1=p_2=2`$.

**F7. Disputes (none that holds).** I found no dispute by a person. There is one public machine review of an earlier version of the primes paper (pith.science, 3 August 2026) with four "major objections". None of them holds for v3. (1) The cube lemma (Lemma 2.13) is true; I checked all 256 cases. (2) The paper has $`2^Q\le P_Q\le3^Q`$; the review read $`2Q`$ and $`3Q`$. The upper bound is known. In my table the lower bound fails for $`Q=2,4,8,16`$ and holds for $`Q=32,\dots,2048`$; the argument needs it only for large $`Q`$. (3) The part on return times is no longer in v3. (4) The count left to the reader (Lemma 3.23) follows from Lemma 2.13 by a change of signs. In Section 4 of v3 I also found three small slips, all harmless: in hypothesis (4.2) the maximum over $`1\le k\le K`$ is missing; the running index in the definition of $`M'`$ is wrong; and the "trivial bound $`\Lambda(n)\le\log n`$" (l. 2251) is not enough for the estimate next to it, but the Brun-Titchmarsh inequality gives that estimate.

## 3. The question and the match

**As stated.** Bourgain recalls the Wiener-Wintner theorem for a bounded measurable $`f`$, with one null set for all $`z`$ on the unit circle. Then he writes: "Presently, I do not know of an analogue result for "arithmetic sets" $`\Lambda`$, as considered in [B2] or this paper. The question was brought to my attention by B. Weiss." (I quote from the sheet, see Section 8.)

**Which sets.** "This paper" proves the pointwise theorem for the primes (zbMATH 0662.47006). [B2] is one of his two papers in Israel J. Math. 61 (1988), pages 39-72 and 73-84. Both treat the values $`p(n)`$ of polynomials with integer coefficients (zbMATH 0642.28010 and 0642.28011). So, as far as the reviews show, the sets are $`\lbrace p(n)\rbrace`$, first of all the squares, and the primes. The first of the two papers also treats random sets; they are not arithmetic, and I make no claim about them. The sets $`\lbrace [p(n)]\rbrace`$ are "further examples" of the 1989 paper only.

**Which weights.** *Reading 1:* the weight is $`z^{\lambda}`$ for $`\lambda\in\Lambda`$. *Reading 2:* the weight is $`z^n`$, where $`n`$ is the index of the element. Reading 1 is the natural one. A set has no index, and Bourgain writes the means over a set in this way: $`\lvert\Lambda\cap[1,N]\rvert^{-1}\sum_{n\le N, n\in\Lambda}z^n`$ (1989, formula (2.2)).

| Set | Reading 1 (natural) | Reading 2 |
|---|---|---|
| $`\lbrace P(n)\rbrace`$, degree at least 2 | yes, for $`p>1`$: paper 1, Theorem 1.1 | yes, for $`p>1`$: paper 2, Theorem 1.1 |
| $`\lbrace an+b\rbrace`$ | classical, also in paper 1 | classical |
| primes | claimed, for $`p>1`$: arXiv:2601.10459v3 | no source found |

**Is it answered as stated?** In Reading 1 yes, if the sources are correct. Together they cover all the sets named above, and more functions than Bourgain asks for. Paper 1 also has a uniform version: if $`T`$ is ergodic and $`f`$ is orthogonal to all eigenfunctions, the averages tend to 0 uniformly in $`\theta`$, for each fixed $`P`$ and without a rate. In $`L^1`$ the statement fails already at $`\theta=0`$ for squares (Buczolich-Mauldin), for all monomials $`n^d`$ with $`d\ge2`$ and for the primes (LaVictoire); I read this in arXiv:1907.11060v3 and arXiv:2601.10459v3.

**Theorem 1.1 of paper 1, verbatim (l. 125-133).** "Let $`1<p\le\infty`$ and $`f\in L^p(\mu)`$. There is a measurable set $`X_f`$ of full measure such that, for every $`x\in X_f`$, the averages (1.1) converge for all admissible $`P`$ and all $`\theta\in𝕋`$. If $`T`$ is ergodic and $`𝔼(f\mid𝒦)=0`$, we can choose $`X_f`$ so that for each $`x\in X_f`$ and each nonconstant admissible $`P`$, $`\lim_{N\to\infty}\sup_{\theta\in𝕋}\lvert A^\theta_{N,P}f(x)\rvert=0`$." Here (1.1) is $`\frac1N\sum_{n=1}^Ne(\theta P(n))f(T^{P(n)}x)`$. Admissible means $`P\inℚ[t]`$, $`P(ℤ)\subseteqℤ`$, and $`P(n)\ge0`$ for $`n\ge1`$ if $`T`$ is not invertible.

**The primes.** The abstract of arXiv:2601.10459v3 says: for every measure preserving system and every $`f\in L^p`$, $`1<p\le\infty`$, there is one set of full measure on which $`\frac1N\sum_{n\le N}e(p_n\theta)f(T^{p_n}x)`$ converges for all $`\theta\in[0,1]`$. Theorem 1.2 is this statement for $`f\in L^\infty`$, with the misprint of F2. The text after it allows $`p>1`$ and says that $`p=1`$ is false. Section 4 also claims the uniform version: if $`f`$ is orthogonal to all eigenfunctions, the supremum over $`\theta`$ tends to 0. For non-ergodic $`T`$ this can fail, so the reduction to ergodic $`T`$ must be made first; in the paper it comes second. This slip is harmless for the theorem. (Example: $`T(x,y)=(x,y+x)`$ on the torus and $`f(x,y)=e(y)`$. Here $`f`$ is orthogonal to all eigenfunctions, but $`e(n\theta)f(T^n(x,y))=e(y)e(n(\theta+x))`$, so the averages have modulus 1 for $`\theta=-x`$.) The paper contains no statement about the use of AI.

**Status and literature.** Both papers of Wang exist only as version 1 on Hexagon (looked up again at 05:14 UTC on 31 December 2026), without a journal, a comment or an erratum. I found no earlier and no other proof for squares or polynomials with one null set. In 2021 Buczolich and Eisner wrote that convergence of "polynomial averages with polynomial weights, is still open in general". Earlier results have a fixed $`\theta`$ (Bourgain's theorem on a skew product; Mehlhop-Slomian 2024; Eisner-Krause 2016 for the weights $`e(n\theta)`$, with uniform decay for squares on small sets of $`\theta`$) or linear times (Lesigne, Frantzikinakis, Host-Kra, Krause, Becker-Jamneshan-Thiele, Fragkos-Krause). I searched the arXiv API (47 different queries by subject and by author), OpenAlex, Crossref, zbMATH Open, GitHub, Hexagon and the web.

## 4. Table of steps

Notation: $`L=N^d`$, $`\kappa=1/40`$, $`c=1/(8(d-1))`$. $`T`$, $`M_R`$, $`E`$ stand for $`T_N^\theta`$, $`M_{N,R}^\theta`$, $`E_N^\theta`$.

### Paper 1

| No. | Place | What I checked and why it holds | Mark |
|---|---|---|---|
| 1 | §1, l. 79-82 | $`P(n)`$ is strictly increasing from some $`n_0`$ on, so the means over the sequence and over the set of its values have the same limit. This connects the theorem with Bourgain's wording. | OK |
| 2 | §1, l. 84-92, 109-114 | For fixed $`\theta`$ the skew product $`(Tx,z+\theta)`$ gives convergence. For a rotation by $`\alpha`$ the choice $`\theta=-\alpha`$ gives $`f(x)`$ for every $`N`$, so the Kronecker factor must appear. | OK |
| 3 | 6.1, l. 1797-1811 | Near arcs: $`\xi+\theta=a/q+u`$, $`q\le N^\kappa`$, $`\lvert u\rvert\le N^\kappa/L`$. The Riemann sums have error $`O(N^{2\kappa-1})`$. The cutoff at $`a/q`$ is 1, because $`100R^2\lvert u\rvert\le100N^{3\kappa-d}`$. The other centres, at most $`4N^{1/10}`$, are at distance at least $`1/(2qN^{1/20})`$, where $`\Phi`$ is negligible. | OK |
| 4 | 6.1, l. 1813-1847 | Other frequencies: Leng's Theorem 4 with step 1, or Weyl's inequality, gives a power saving for $`T`$. For $`q>N^\kappa`$ one has $`\lvert\Gamma_P\rvert\lesssim q^{-c}`$, and at most one cutoff per dyadic $`R`$ is not zero. | OK |
| 5 | 6.1, l. 1849-1854 | The derivative divided by $`L`$ replaces $`\psi`$ by $`2\pi iP(Nt)\psi(t)/L`$, which is smooth uniformly in $`N`$. Where it falls on the cutoff, $`L\lvert v\rvert\gtrsim L/R^2`$. All bounds are uniform in $`\theta`$. | OK |
| 6 | 6.2, l. 1858-1864 | There are finitely many $`x`$, and the supremum is attained by continuity. So the choice $`\theta_x`$ needs no measurability. | OK |
| 7 | 6.2, l. 1864-1874 | There are at most $`N^b`$ heavy arcs. On each, the midpoint value and the integral of the derivative give $`N^{-c_P}\lVert f\rVert_2`$. The sum is $`N^{b/2-c_P}`$, and $`b<c_P`$. | OK |
| 8 | 6.2, l. 1876-1879 | Proposition 2.1 applies to the light part, with $`\delta=(\log N)^{-A}`$, $`B=A`$, $`\lvert a\rvert\le1`$ on $`S`$, $`a=0`$ elsewhere, $`\lVert f\rVert_2=\sqrt L`$. | OK |
| 9 | 6.2, l. 1879-1881 | All counted points have $`a(x)\ne0`$, so they lie in light arcs. An arc of length $`K/L`$ meets at most $`K+2`$ of these, hence $`L/K\le(K+2)LN^{-b}`$. This is false for large $`N`$, because $`K=N^{o(1)}`$. | OK |
| 10 | 6.2, l. 1883-1886 | For $`N^{b/10}<R\le N^{1/20}`$ Corollary 5.3 applies, because $`R^{4.002}\le N^{0.21}\le L`$. Its supremum over $`\theta`$ is inside the norm, so every choice $`\theta_x`$ is allowed. The sum is $`O(N^{-b\sigma_P/10})`$. | OK |
| 11 | 6.2, l. 1886-1903 | For $`R\le N^{b/10}`$ the symbol on an arc $`D`$ is dominated by a weight $`W_D`$ with $`\int W_D\lesssim R^2/L`$ and $`\sum_DW_D\lesssim R^2`$. A light arc has at most $`LN^{-b}`$ points, so $`\sum_{x\in S}\lvert M_Rf\rvert^2\lesssim R^4N^{-b}\lVert f\rVert_2^2`$. The total is $`O(N^{-3b/10})`$. | OK |
| 12 | 6.2, l. 1905-1915 | For squares and $`N^{1/20}<R\le\sqrt N`$ one has $`R^{3.002}\le N^{1.501}\le N^2`$, so the stronger case of Corollary 5.3 applies. | OK |
| 13 | 6.3, l. 1919-1943 | Periodisation changes the kernel by $`O(N^{-A})`$ in $`\ell^1`$, because $`L/R^2\ge N`$. The new kernel $`L^{-1}W_N(k/L)e(k(\theta-\eta))`$ has a fixed compact support, so a bounded $`f`$ may be cut to $`[-C_6L,C_6L]`$. | OK |
| 14 | 6.4, l. 1947-1966 | The transfer gives $`\lVert\sup_\theta\lvert Ef\rvert\rVert_{L^1(\mu)}\lesssim(\log N)^{-A}\lVert f\rVert_\infty`$. For $`A>1`$ the sum over $`N=2^j`$ is finite. A countable dense set of $`\theta`$ suffices, because the kernels are absolutely summable. | OK |
| 15 | 6.4, l. 1968-1988 | (6.2) is proved for a finite family of parameters and kernels cut at $`D`$. Then the orbit length, $`D`$ and the family grow in this order, which is correct. The bound $`R^{-\sigma_P}`$ is summable. | OK |
| 16 | 6.5, l. 1992-2027 | For fixed $`R`$, van der Corput's inequality leaves only the scalar $`e(h\beta)`$, so Birkhoff's theorem is used for countably many functions. Because $`𝔼(f\mid𝒦)=0`$, the spectral measure has no atoms, and the mean of $`\lvert\langle f\circ T^h,f\rangle\rvert^2`$ tends to 0. The backward part uses $`T^{-1}`$. | OK |
| 17 | 6.5, l. 2029-2036 | For every $`R_0`$ the upper limit in $`N`$ is at most $`\sum_{R>R_0}M_R^\ast f`$, with the maximal functions of (6.2). The full sum is finite almost everywhere, so this tail tends to 0. The limits in $`R`$ and $`N`$ are in the right order. | OK |
| 18 | 6.5, l. 2038-2047 | Countably many smooth weights and rational $`t\in[1,2]`$ give sharp cutoffs and all $`N`$. The errors are at most $`\lVert f\rVert_\infty`$ times a Riemann sum, uniformly in $`\theta`$. | OK |
| 19 | 6.5, l. 2049-2053 | In degree 1 the congruence modulo $`a`$ is a finite sum of characters, which only shift $`\theta`$. | OK |
| 20 | 6.6, l. 2057-2072 | For an eigenfunction the average is $`f(x)`$ times a scalar mean that converges for every $`\theta`$. The span of the eigenfunctions is dense in $`L^p(𝒦)`$. | OK |
| 21 | 6.6, l. 2074-2088 | Bourgain's maximal inequality controls the error for all $`N`$ and $`\theta`$ at once. The truncations $`f_M`$ and $`g_M=f_M-𝔼(f_M\mid𝒦)`$ satisfy $`\lVert f-g_M\rVert_p\le2\lVert f-f_M\rVert_p`$. | OK |
| 22 | 6.6, l. 2090-2098 | $`P(D(m-1)+r)`$ has integer coefficients. $`T`$ is not replaced by a power, so $`𝒦`$ does not change. $`ℚ[t]`$ is countable, so one set serves all $`P`$. | OK |
| 23 | 6.7, l. 2102-2126 | A general system is reduced to its orbit process, the two-sided extension and the ergodic decomposition. The exceptional set is a countable union of projections of Borel sets along the circle, so it is analytic and universally measurable. For non-invertible $`T`$ it depends only on forward coordinates. | OK |
| 24 | 6.7, l. 2128-2148 | If $`T`$ is ergodic and not invertible, the extension is ergodic. Equal correlations show that the function stays orthogonal to all eigenfunctions. | OK |

### Paper 2

| No. | Place | What I checked and why it holds | Mark |
|---|---|---|---|
| 1 | (2.1), l. 234-246 | Proposition 7.5 of [KMPWW] with $`p=4`$ needs $`m\le-24(l+1)`$, which holds. The loss $`2^{o(l)}`$ is harmless. | OK |
| 2 | (2.2), l. 248-254 | The adjoint has the shifts $`Q(n)`$ and $`-P(n)`$. Their degrees $`d<D`$ differ, although $`P`$ and $`P+Q`$ have the same degree. | OK |
| 3 | Lemma 2.1, l. 269-294 | Exponent 4/3: Theorem 6.1 of [KMPWW] is used on $`ℤ^2`$ for $`b_L(x_1)g(x_1+x_2)`$ and $`b_L(x_1)h(x_1+x_2)`$ at the parameter $`2\delta`$. The Fourier support grows by $`O(1/L)`$, which the margin allows. | OK |
| 4 | Lemma 2.1, l. 297-358 | Exponent 1: the final powers $`c_0-\lambda/2`$, $`\lambda c_1/4`$ and $`5\lambda/8`$ are positive. Smooth weights follow by partial summation. See F6(b). | OK |
| 5 | Lemma 2.2, l. 371-398 | With $`\delta=4/R`$, denominators above $`R/2`$ stay away from fractions with denominators up to $`R/4`$. Letting $`N\to\infty`$ along multiples of $`L`$ removes $`N^{-c}`$. The constant does not depend on the group. | OK |
| 6 | l. 400-450 | The discarded part has $`\delta=8/R`$ with $`R\approx2^{j/K}`$, so it is $`O(2^{-c'j})`$. Line (iii) has $`\delta=2^{d+3}/R`$ and bounded overlap in $`j`$. | OK |
| 7 | (3.1), (3.2), l. 469-493 | A signed sum of four centres is 0 or at distance at least $`R^{-8}>2/W`$ from 0. So $`\lVert F\rVert_4=\lVert𝒫_{2l,W}f\rVert_4`$, and (2.1) applies. | OK |
| 8 | Lemma 3.1, l. 507-554 | The mesh is $`q/N`$ with $`q\le R^2`$, there are at most $`R^4`$ pairs, and the derivative costs $`R^D`$, so the error is $`R^{6+D}/N`$. Signs and output frequencies agree. | OK |
| 9 | Lemma 3.2, l. 561-617 | In the chaining the costs $`2^{m(r/2-1)}`$ and $`R2^{m(r/4-1)}`$ meet at $`2^{mr/4}=R`$, which gives $`R^{2-4/r}`$. For $`r=2`$ the cost is $`1+l`$. | OK |
| 10 | (4.1), l. 622-659 | The multipliers and kernels of the signed sums cost $`O(1+\log(2+B_\ast))`$. Calderón-Zygmund theory and Khintchine's inequality finish the proof. | OK |
| 11 | Lemma 4.1, l. 693-783 | The energy sum telescopes. $`\Pi_H`$ is kept on one side only, so $`A`$ and $`S_\ast`$ can both be used. $`D\ge2`$ is used here. Lépingle's inequality treats the martingale part, and averaging over grids the rest. | OK |
| 12 | (5.1)-(5.4), l. 798-912 | Identity (5.2) follows from the frequency supports, also modulo 1. One gets $`A\lesssim J`$, $`S_\ast \lesssim(1+l)\sigma J`$, $`J_\ast \lesssim\sigma J`$, so the path costs $`(1+l)\sigma^{1/2}J`$. | OK |
| 13 | l. 916-989 | The shifts cost a logarithm. In (i) and (ii) the exponent $`2-4/r-c/2+2\epsilon`$ is negative. In (iv) integration by parts in $`t`$ gives $`R^{d-D}`$. All errors are summable, and Theorem 1.3 follows. | OK |
| 14 | 6.1, l. 994-1028 | Theorem 1.2: if the expectation of $`g`$ on the rational factor is 0, its spectral measure has no rational atoms, so the $`L^2`$ limit is 0. | OK |
| 15 | 6.1, l. 1030-1063 | Sharp cutoffs are reached as in paper 1. If $`g`$ is invariant under $`T^q`$, Bourgain's theorem of 1989 applies. Rational coefficients are treated by residue classes. | OK |
| 16 | 6.2, l. 1067-1085 | Theorem 1.1: van der Corput's inequality leaves the scalar $`e(h\theta)`$ and the pair $`P(n),P(n+h)`$. The difference has degree $`D-1\ge1`$, so Theorem 1.2 gives 0 for each $`h\ge1`$. This needs $`\deg P\ge2`$. | OK |
| 17 | 6.2, l. 1085-1124 | The periodic part is elementary, $`L^p`$ follows from the maximal inequality, and non-invertible $`T`$ from the two-sided extension. The statement on return times follows. | OK |

## 5. Cited theorems

| Theorem | Hypotheses, and why they hold | Where I read it |
|---|---|---|
| J. Bourgain, Publ. Math. IHES 69 (1989), 5-41, Theorem 1 with (1.7) | A polynomial with integer coefficients and $`f\in L^r`$, $`r>1`$. Rational coefficients are reduced to this case. | Numdam PDF |
| [KMPWW] D. Kosz, M. Mirek, S. Peluse, R. Wan, J. Wright, arXiv:2411.09478v4 (2 September 2026), Theorem 6.1 | Integer polynomials of different degrees $`d_1<\dots<d_k`$; $`1<p_i<\infty`$, $`\sum1/p_i=1/p\le1`$; $`\delta\in(0,1]`$, $`N\ge1`$; for some $`j`$, $`f_j\in L^2`$ and its $`j`$-th Fourier transform vanishes on the arcs of radius $`N^{-d_j}\delta^{-C_2}`$ around fractions with denominator at most $`\delta^{-C_1}`$. It is used with $`C_1=C_2=1`$ and the degrees $`d<D`$, also for full averages, which the theorem allows. | TeX, l. 3373 |
| [KMPWW], Proposition 7.5 | $`m\le-6\max\lbrace p,p'\rbrace (l+1)`$; here $`p=4`$ and the scale is at least $`2^{24(l+1)}`$. | TeX, l. 3701 |
| J. Leng, arXiv:2312.10772v5 (12 August 2024), Theorem 4 | It is used for the circle with step 1, and Weyl's inequality can replace it. | TeX |
| P. Zorin-Kranich, arXiv:1908.05937v2 (Bernoulli 26 (2020), 2311-2318), Theorem 1.1 | It is used with weight 1 and $`p=2`$. | TeX |

[KMPWW] and Leng are preprints without a journal reference on arXiv; [KMPWW] says that referees' reports are incorporated. The sources that only Sections 2-5 of paper 1 use belong to parts A and B.

## 6. Tests

These are evidence, not proof. Programs and outputs are in `programs/C`.
- (6.1) for $`n^2`$, $`N=32,\dots,2048`$: the supremum of the remainder symbol (main terms up to $`\sqrt N`$) times $`N^{1/4}`$ stays between 0.90 and 1.08.
- Theorem 1.2 for squares, seven inputs: the normalised left side falls from 0.12-0.25 ($`N=16`$) to 0.03-0.11 ($`N=256`$). The kernel formula of 6.3 holds to rounding error for $`N=512`$.
- Paper 2: (2.2), the norm identity behind (3.2), and (5.2) hold to rounding error. In Lemma 2.2 on $`ℤ/p`$ the largest ratio found falls from 0.61 ($`p=5`$) to 0.27 ($`p=101`$).
- Exact arithmetic: 61336 coefficients of $`P(D(m-1)+r)`$ are integers. Lemma 2.13 of the primes paper holds in all 256 cases.

## 7. Text for the catalogue

**"Solution" column (only if parts A and B are positive):** Yes (claimed): for every f ∈ L^p, p > 1, there is one null set outside which the means (1/N) Σ_{n≤N} z^{P(n)} f(T^{P(n)}x) converge for all |z| = 1, for the squares and for every integer-valued polynomial P: Z. Wang, [hexagon:2612.12324v1](https://hexagonmath.org/abs/2612.12324v1), 30 December 2026, Theorem 1.1 (unrefereed, AI-assisted; proof checked by this project); for the primes: J. Fornal, A. Fragkos, B. Krause, M. Lacey, H. Mousavi and Y.-C. Sun, [arXiv:2601.10459v3](https://arxiv.org/abs/2601.10459v3), 9 July 2026, abstract and Theorem 1.2 (unrefereed, not checked by this project).

**Not covered:** other arithmetic sets, such as {[p(n)]} with a real polynomial p. For p = 1 the statement is false for the squares.

**"Previous results" and "What remains" (LaTeX, under the same condition):**

```latex
Z.~Wang, hexagon:2612.12324v1 (30 December 2026, AI-assisted, unrefereed), Theorem~1.1: for \(1<p\le\infty\) and \(f\in L^p\) there is one set of full measure on which \(\frac1N\sum_{n\le N}e(\theta P(n))f(T^{P(n)}x)\) converges for all real \(\theta\) and all integer-valued polynomials \(P\) (with \(P(n)\ge0\) if \(T\) is not invertible); this project checked the proof. For the weights \(e(n\theta)\) and \(\deg P\ge2\) see hexagon:2612.12200v1, Theorem~1.1 (also checked). The primes are claimed in arXiv:2601.10459v3, abstract and Theorem~1.2 (unrefereed, not checked by this project).

\paragraph{What remains} An independent check of the paper on the primes. Other arithmetic sets, for example \(\{[p(n)]\}\) with a real polynomial \(p\), are not covered. For \(f\in L^1\) the statement fails for the squares already at \(\theta=0\) (Buczolich and Mauldin; see arXiv:1907.11060v3).
```

## 8. What I did not check

- Sections 2 to 5 of paper 1, beyond the statements that Section 6 uses.
- The proofs of the cited theorems in Section 5.
- The proof in arXiv:2601.10459v3, apart from the four points in F7 and a reading of its Section 4.
- The preprint IHES/M/87/41: the server refuses automatic access, and I did not try another way. So I took the quotation from the sheet, and I have not seen formula (80) or the reference list, which would show which of the two Israel papers is [B2]. Both Israel papers are closed; I used the zbMATH reviews.
- MathSciNet and sources behind a login.
