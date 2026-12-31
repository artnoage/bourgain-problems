*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the preceding version of `spectral-property-2d/SPECTRAL-PROPERTY-2D.md` together with a list of 24 corrections; the published version contains these corrections and the remarks of this report. The programs are unchanged. `STABILITY-2D-v1.md` is the version before `NOTE-STABILITY-DIMENSION-2.md`. sha256 of the original report: 5917d0e13795a6e13ec8553991164e91a47f94e3b6a438359a91829899371d5a.*

*Display version of 31 December 2026: the formulas are written in the form that GitHub shows without damage. The content is unchanged.*

# Audit of "The spectral property of Fibich–Merle–Raphaël in dimension 2"

*30 December 2026. The auditor is an AI agent. It took no part in writing the text, the programs or the corrections, and it did not open the reports of the author's helpers. This is not a review by a human mathematician.*

## 1. Result

**The part as a whole: VALID.** The verdict is for the text together with its 24 corrections, the three programs, and the agreement of the statements. I found no error and no gap.

* Theorem 1 and Corollary 2 are proved for all real $`\varepsilon_1,\varepsilon_2\in H^1(ℝ^2)`$, with the explicit constant $`\delta_0=\frac1{20}`$.
* Corollary 2 has exactly the hypotheses of the "Spectral Property" of [FMR, p. 3] for $`N=2`$, and of Theorem 1.1 in `STABILITY-2D-v1.md`. It proves that theorem with $`\delta_*=\frac1{20}`$.
* So the note no longer depends on a computation without rigorous error bounds, as soon as it cites this document. The passages of the note that have to be changed are listed in finding 9.
* Findings 1–7 are cosmetic: none concerns the validity of a proof or of a check. Finding 8 is an optional remark.
* The frozen text *without* the corrections file would be VALID WITH MINOR FIXES. The fixes are the corrections themselves: nos. 5, 6, 8, 12, 13 complete statements and proofs, no. 15 corrects a rounded number, and the others concern credit, references, wording and the list of trusted operations.

**Object.** The first version of the folder `spectral-property-2d`. All 16 files listed in its `SHA256SUMS` have the listed checksums.

| file | sha256 |
|---|---|
| `SPECTRAL-PROPERTY-2D.md` | `882a15f766da6e34c840f27944380a3eef54225e35bce3193617e9a48cbc067c` |
| `SPECTRAL-PROPERTY-2D-CORRECTIONS.md` | `3b884f994de424316c574e88f890c4f7c902e42a48f3710d5095a4b636b2267d` |
| `verify_sp2.py` | `2770c97ca01e096ca821ac0f644d69d9ea5cf7f0a328aa039b5ad1b088fcde9f` |
| `verify_sp2_second.py` | `4a5c15dc98d40eadcc83974f7b8dd7006e277854bf65d19d9ae933fab0f94772` |
| `verify_unique.py` | `f78997b844d777a0c124fc9171458f03ca177fec668f987c531aa7756207e3e4` |
| `STABILITY-2D-v1.md` (only Theorem 1.1, Corollary 1.2, Sections 8.3, 8.4) | `403d181a50a5e0fb7d93a7835838d4fa755863439e6260844bb1039f34bfd551` |

## 2. Verdicts

I derived every statement line by line, twice, and read text and programs a third time before writing this report.

| item | verdict | main points of my derivation |
|---|---|---|
| Sections 0–1: (0.1), (1.1), (1.2), continuity of $`B_l,q_l`$ | VALID | $`Q_2=Q+2rQ'+r^2(Q-Q^3)`$ follows from $`r^2Q''=r^2(Q-Q^3)-rQ'`$. (1.1) is exact algebra for each $`\delta\in[0,1)`$, so no compactness is used. |
| (2.2)–(2.4) | VALID | $`H'=-u'^2/r`$, $`H\ge-\frac14`$; $`u\to0`$ gives $`u'\to0`$, $`H\to0`$, $`H>0`$. |
| Lemma 1 (shooting) | VALID | The sets Z, N are open, disjoint and non-empty. Hypothesis (a) is needed, and certified, for all $`\beta`$ of the interval; $`u_\beta(R)<1`$ gives $`u''(T)>0`$ in case N. |
| Lemma 2 (decay), (2.5), (2.6) | VALID | $`p=-u'/u`$ satisfies $`p'=p^2-p/r-1+u^2`$; $`p\le1`$ at one point leads to $`p\to-\infty`$. |
| Identification $`Q=u_{\beta^*}`$ | VALID | Uses Lemma 14 (or Kwong's theorem). |
| (3.1)–(3.3) | VALID | Parseval and density. (3.3) is an identity plus the term $`(l^2-l'^2)\int w^2dr/r\ge0`$. Finding 2 is a remark on wording. |
| Lemma 3 | VALID | $`w^2=o(\lvert\log r\rvert)`$ for $`l=0`$ at both ends; the constant $`\frac32`$ in the proof of (b) is right. |
| Lemma 4 | VALID | (4.2) checked by differentiation; signs of the jump terms; boundary terms at $`0`$, at $`r_0`$ and at $`\infty`$. |
| Lemma 5 | VALID | $`l=0`$ and $`l\ge1`$ separately; the boundary term at $`0`$; the identity holds for every $`w\in E_l`$. |
| Lemma 6 | VALID | (4.4) derived again; second derivation in Section 6. |
| Proposition 7 | VALID | With correction 5 (item (0)). |
| Theorem 1, first proof | VALID | With corrections 5 and 6. |
| Corollary 2 | VALID | |
| Lemma 8 | VALID | With correction 8. The three remainders in (c) summed again. |
| Section 6.3: recurrences, bounds, rule for the zeros | VALID | |
| Lemma 9, the constants $`\eta,\eta_1,\gamma,\gamma_1,\gamma_m`$, (6.5) | VALID | |
| (7.1), Lemma 10, Lemma 11, Lemma 12 | VALID | With correction 12 (bounds $`\epsilon_V,\epsilon_g`$). Finding 4 is a remark on completeness. |
| Proposition 13 | VALID | With correction 13. |
| Theorem 1, second proof | VALID | The surplus $`\frac1{1024}`$ pays for the defect $`e`$, by (4.4) and (7.1). |
| Lemma 14 and (a), (b), (c) of Section 8 | VALID | |
| `verify_sp2.py`, `verify_sp2_second.py`, `verify_unique.py` | VALID | They compute what the text says (Section 7). |
| Agreement with [FMR] and with Theorem 1.1 of the note | VALID | Section 3. |
| **The part as a whole** | **VALID** | |

The 24 corrections are accurate. Each OLD text occurs exactly once, all replacements can be made together, and the statements on credit agree with [FMR], [YRZ], [Ano] and [Per]. Two of them contain a loose phrase that no proof uses (findings 3 and 5).

## 3. Agreement of the statements

| | [FMR, p. 3, (6)–(8)], $`N=2`$ | Theorem 1.1 of the note | Corollary 2 |
|---|---|---|---|
| $`V_1`$ | $`\frac2N(\frac4N+1)Q^{4/N-1}rQ'=3Q\,rQ'`$ | $`3Q\,y\cdot\nabla Q`$ | $`3Q\,rQ'`$ |
| $`V_2`$ | $`\frac2NQ^{4/N-1}rQ'=Q\,rQ'`$ | $`Q\,y\cdot\nabla Q`$ | $`Q\,rQ'`$ |
| $`Q_1,Q_2`$ | $`\frac N2Q+y\cdot\nabla Q`$, $`\frac N2Q_1+y\cdot\nabla Q_1`$ | $`\Lambda Q,\ \Lambda Q_1`$ | the same |
| conditions on $`\varepsilon_1`$ | $`Q,\ Q_1,\ y_iQ`$ | the same | the same |
| conditions on $`\varepsilon_2`$ | $`Q_1,\ Q_2,\ \partial_{y_i}Q`$ | the same | the same |
| lower bound | $`\delta_0(\int\lvert\nabla\varepsilon\rvert^2+\int\lvert\varepsilon\rvert^2e^{-\lvert y\rvert})`$ | the same | the same |
| functions | all $`\varepsilon\in H^1`$ | all of $`H^1`$ | all of $`H^1`$ |
| constant | some $`\delta_0>0`$ | some $`\delta_*>0`$ | $`\frac1{20}`$ |

* The function $`Q`$ is the same in all three. [FMR, p. 2] takes the positive solution of $`\Delta Q-Q+Q^3=0`$, the note the positive radial solution with $`Q\to0`$, the document the positive radial solution in $`H^1`$. Lemma 14 covers every positive radial solution that tends to $`0`$.
* Theorem 1 is stronger than what is used. It needs only four scalar conditions: $`(\varepsilon_1,Q)=(\varepsilon_1,y_1Q)=(\varepsilon_1,y_2Q)=0`$ and $`(\varepsilon_2,Q_1+\frac7{20}Q_2)=0`$.
* Corollary 1.2 of the note (bounded $`\varepsilon`$ with $`\nabla\varepsilon\in L^2`$) follows from Theorem 1.1 as the note says. I checked the cut-off, the correction by fixed test functions and the limit.

## 4. Findings

**1. `SHA256SUMS` (cosmetic).** The corrections file is not listed, although it completes several statements. Add the line

```
3b884f994de424316c574e88f890c4f7c902e42a48f3710d5095a4b636b2267d  SPECTRAL-PROPERTY-2D-CORRECTIONS.md
```

**2. Section 3, proof of (3.1) (cosmetic).** (3.1) is stated for $`\lvert\tilde V\rvert\le Ce^{-r}`$, and then "the same identity with Ṽ = 1" is used. The computation is the same, so nothing is missing. Corrected text:

```
For ε ∈ C_c^∞(R²) this is Parseval's identity in θ for ε, ∂_rε and r^{-1}∂_θε, and for these ε it holds for every bounded
continuous Ṽ. With Ṽ = 1 it shows that ε ↦ ...
```

**3. Correction 12 (cosmetic).** It says "with coefficients rounded down one after the other". The program computes `-(ex[-1]//(n << j))`, and this rounds *up*. In both cases the error of each rounding is less than one unit, and the bound of $`2\cdot65`$ units is right. Corrected text:

```
with coefficients rounded one after the other to multiples of 2^{-320} (each rounding error is less than one unit)
```

**4. Section 7.4 (cosmetic).** Lemma 12 assumes $`R\ge16`$ and $`m<R/2`$. The program tests only the first condition; the second is trivial. Add:

```
Lemma 12 applies because R = 24 ≥ 16 and m ≤ 5 < R/2.
```

**5. Correction 7, last sentence (cosmetic).** "So an undefined operation can only make a check fail" is not quite right. With the value nan, the loops that halve the radius (in `integrate_Q`, in `sweep`, and in `integrate` of `verify_unique.py`) do not end. A wrong PASS is impossible. Corrected text:

```
So an undefined operation can make a check fail, stop the program or keep it from ending, but it can never make a check pass.
```

**6. `README.md`, table for `verify_sp2.py` (cosmetic).** After correction 5 the three lines (Q) are item (0) of Proposition 7. Add "Proposition 7 (0)" there.

**7. Section 9, values quoted from the deposits (cosmetic).** The values are quoted correctly, but a reader will not find most of them in the paper [Ano], which prints only $`-0.6534`$ and $`0.16328`$. They are in the file `validity/expected/verify_d2.txt` of the archive `nls-spectral-release.zip` of the same deposit. The values for [Per] follow from the file `results/cases/pos_d2.txt` of the deposit [Per]. Name these files.

**8. Optional remark: a larger class of functions.** The proof gives Theorem 1 for all real $`\varepsilon`$ with $`\nabla\varepsilon\in L^2`$ and $`\int\varepsilon^2e^{-\lvert y\rvert}<\infty`$. In this class (3.1) follows directly from Parseval's identity for almost every $`r`$ and Fubini's theorem, the coefficients lie in $`E_l`$, the scalar products converge absolutely, and Lemmas 3–6 are already stated on $`E_l`$. So Corollary 1.2 of the note would follow without a cut-off. Nothing depends on this.

**9. For the note `STABILITY-2D-v1.md`.** If the note is to use this document, these passages change:

* The opening, "What is quoted" (lines 7–11).
* Section 8.3, first sentence (line 914) and last bullet (line 919: "The present note does not use it").
* Section 8.4, the bullet on the separate document (line 943: "At the time of this version nobody else has checked it", "Nothing in this note depends on it").
* The sentence after Theorem 1.1 (line 141). Proposed text:

```
Apart from the textbook facts in Section 9, this is the only fact in this note that is used and not proved here. It holds with
δ_* = 1/20: this is Corollary 2 of the separate document "The spectral property of Fibich–Merle–Raphaël in dimension 2", which has
the same Q, operators, conditions, weight and class of functions, and in which all computations are done with rigorous error bounds.
The original proof [FMR] determines the numbers of zeros and the signs numerically, without error bounds; see Section 8.3.
```

## 5. The points of special care

**(a) The ground state.**

* *Existence.* Lemma 1 needs (a) for every $`\beta`$ in $`[\beta_-,\beta_+]`$, (b) for $`\beta_-`$, (c) for $`\beta_+`$. All three are certified. My own program confirms them: for $`\beta_-`$, $`u>0`$ up to $`r=57.27`$ and $`H<0`$ there; for $`\beta_+`$, $`u<0`$ at $`r=59.40`$.
* *Positivity.* On $`[0,24]`$ it is certified for all $`\beta`$ of the interval; beyond $`24`$ it is part of Lemma 1.
* *Uniqueness.* Lemma 14 is a complete proof, given (a), (b), (c) of Section 8. Kwong's theorem is an alternative.
* *The exact value $`Q(0)`$ is not known.* All enclosures hold for every $`\beta`$ in the interval: it is the starting ball in the first program and the initial error $`e_0`$ in the second.
* *Derivatives.* Only $`rQ'`$ enters the potentials, and $`Q''`$ is eliminated by the equation. $`rQ'`$ has its own error bound (the bound for $`u'`$ on the disc; $`\mu_1`$ in Lemma 10).
* *Tail.* For $`r\ge24`$, Lemma 2 gives $`0<Q\le Q(24)e^{-(r-24)}`$ and $`\lvert rQ'\rvert\le(r+1)Q(24)e^{-(r-24)}`$, with $`Q(24)<2.6973\cdot10^{-11}`$.

**(b) Angular momenta.**

| operator | $`l`$ | how | condition |
|---|---|---|---|
| $`L_1`$ | 0 | computation: one zero, sign of $`\langle\varphi,f\rangle`$ | $`(\varepsilon_1,Q)=0`$ |
| $`L_1`$ | 1 (cos and sin) | computation: one zero, sign | $`(\varepsilon_1,y_iQ)=0`$ |
| $`L_1`$ | 2 | computation: no zero | none |
| $`L_1`$ | $`\ge3`$ | inequality (3.3) from $`l=2`$ | none |
| $`L_2`$ | 0 | computation: one zero, sign | $`(\varepsilon_2,Q_1+\frac7{20}Q_2)=0`$ |
| $`L_2`$ | 1 | computation: no zero | none |
| $`L_2`$ | $`\ge2`$ | inequality (3.3) from $`l=1`$ | none |

The conditions $`(\varepsilon_1,Q_1)=0`$ and $`(\varepsilon_2,\partial_iQ)=0`$ are not used.

**(c) Zeros.**

* *Start at $`r=0`$.* The regular solution starts with its power series at $`0`$: $`(n+2)(n+1+m)a_{n+2}=F_n`$. The remainder is bounded by Cauchy's estimate on a disc around $`0`$, where the solution is bounded by (6.2) with $`\rho=0`$. Nothing is neglected near $`0`$.
* *Between mesh points.* The sign of $`W`$ is certified at every mesh point. On each step either the range of $`W`$ excludes $`0`$, or the range of $`W'`$ excludes $`0`$ and $`W`$ is strictly monotone. Beyond $`r=24`$, Lemma 9 excludes zeros.
* *Which theorem gives the index?* None is used. With exactly one zero $`r_0`$, Lemma 4 is applied to $`W`$ on $`[0,r_0]`$ and to $`-W`$ on $`[r_0,\infty)`$; this gives $`q_l(w)\ge0`$ for all $`w\in E_l`$ with $`w(r_0)=0`$.
* *The logarithm.* For $`l=0`$ the space $`E_0`$ contains the constants and functions growing like $`o(\sqrt{\log r})`$. This is treated by the logarithmic cut-off (Lemma 3(b)) and by $`rw^2\to0`$ at $`0`$. The condition $`\lim rW'\ne0`$, which excludes a bounded zero-energy solution, is certified.

**(d) The inverses.**

* *Existence.* No inverse operator is needed. $`\varphi=r^l(X+cW)`$ with $`c=-X_\infty/W_\infty`$ solves the equation, and Lemma 5 gives $`B_l(\varphi,w)=\langle f,w\rangle`$ for all $`w\in E_l`$.
* *Behaviour at infinity.* For $`l=0`$, $`\varphi`$ is bounded with a limit that is in general not $`0`$, and $`r\varphi'`$ decays exponentially. For $`l=1`$, $`\varphi=O(1/r)`$.
* *Scalar products.* (6.5), with explicit bounds for the parts beyond $`r=24`$. All three are certified to be negative.
* *$`2\times2`$ determinants.* None is used; one combination of $`Q_1,Q_2`$ is enough. With $`J_1=(L_2^{-1}Q_1,Q_1)`$, $`J_3=(L_2^{-1}Q_1,Q_2)`$, $`J_2=(L_2^{-1}Q_2,Q_2)`$ the certified sign at $`\delta=0`$ is $`J_1+2cJ_3+c^2J_2<0`$ for $`c=\frac7{20}`$. With $`J_1>0`$ (printed in [YRZ, Table 27], not certified and not needed here) this implies the usual condition $`J_1J_2-J_3^2<0`$.
* *From signs to positivity.* Lemma 6; second derivation in Section 6 below.

**(e) The programs.** Section 7.

**(f) From nice functions to all functions.** (3.1) holds for all $`\varepsilon\in H^1`$ by density, because both sides are continuous. Lemmas 4–6 hold for every $`w\in E_l`$. The cut-off is applied only to an inequality whose hypothesis $`w(r_0)=0`$ it preserves (Lemma 4) and to an identity without conditions (Lemma 5). So no approximation has to respect the orthogonality conditions.

**Quoted facts.** The text quotes only textbook facts: existence, uniqueness and smooth dependence for ordinary differential equations, the contraction principle (used at the singular point $`r=0`$), Cauchy's estimates, Parseval's identity, density of $`C_c^\infty`$, smoothness and decay of radial $`H^1`$ solutions. Their hypotheses hold where they are used. In particular, Lemma 8 proves that the solution is analytic inside the disc, continuous on it and bounded there before Cauchy's estimate is applied.

## 6. Second derivation of the most critical step

The most critical step is the one from "one zero and one sign" to positivity under one condition, above all for $`l=0`$, where nothing decays. This derivation uses neither the Jacobi identity (4.2), nor Lemma 5, nor formula (4.4).

*Hypotheses.* $`\tilde V`$ is continuous, $`\lvert\tilde V\rvert\le Ce^{-r}`$; $`U=r^lW`$ is the regular zero-energy solution, with exactly one zero $`r_0>0`$.

**Step 1: $`q_l(w)\ge0`$ if $`w\in E_l`$ and $`w(r_0)=0`$.** On $`(0,r_0)`$ and on $`(r_0,\infty)`$ put $`s=rU'/U`$. From $`(rU')'=(l^2/r+r\tilde V)U`$ one gets $`s'=l^2/r+r\tilde V-s^2/r`$. Let $`w`$ be absolutely continuous with $`w'\in L^2`$ and compact support in $`(0,\infty)\setminus\{r_0\}`$. Then

```math
0\le\int r\Big(w'-\frac{sw}r\Big)^2dr=\int\Big(rw'^2-s\,(w^2)'+\frac{s^2w^2}r\Big)dr=\int\Big(rw'^2+s'w^2+\frac{s^2w^2}r\Big)dr=q_l(w).
```

Every $`w\in E_l`$ with $`w(r_0)=0`$ is a limit of such functions in the norm $`N_l^{1/2}`$:

* First multiply by $`\chi_A(r)\chi_A(1/r)`$, where $`\chi_A(r)=1`$ for $`r\le A`$, $`2-\frac{\log r}{\log A}`$ for $`A\le r\le A^2`$, and $`0`$ for $`r\ge A^2`$. The error tends to $`0`$ because $`w^2=o(\lvert\log r\rvert)`$ at $`0`$ and at $`\infty`$ for $`l=0`$, and because $`\int w^2dr/r<\infty`$ for $`l\ge1`$.
* Then replace $`w`$ by $`\mathrm{sgn}(w)(\lvert w\rvert-\epsilon)_+`$, which vanishes near $`r_0`$.

Since $`q_l`$ is continuous in this norm, $`q_l(w)\ge0`$.

**Step 2: the identity for $`\varphi`$, without any cut-off.** Let $`l=0`$, let $`\varphi`$ be regular at $`0`$ and bounded, $`(r\varphi')'=r(\tilde V\varphi-f)`$, $`r\varphi'\to0`$ at $`\infty`$, $`f=O((1+r)^3e^{-r})`$. Then $`r\varphi'(r)=-\int_r^\infty s(\tilde V\varphi-f)\,ds=O((1+r)^4e^{-r})`$, and $`r\varphi'=O(r^2)`$ at $`0`$. For $`w\in E_0`$, $`w=O(\lvert\log r\rvert^{1/2})`$ at both ends. So $`r\varphi'w\to0`$ at both ends, and integration by parts on $`(0,\infty)`$ gives $`B_0(\varphi,w)=\langle f,w\rangle`$ for every $`w\in E_0`$, also for $`w=\varphi`$. For $`l\ge1`$ the boundary terms vanish because $`w\to0`$ at both ends and $`r\varphi'`$ is bounded.

**Step 3: conclusion.** Let $`\langle f,\varphi\rangle<0`$ and $`\langle f,w\rangle=0`$, and suppose $`q_l(w)<0`$. Then $`q_l(\varphi)=\langle f,\varphi\rangle<0`$ and $`B_l(\varphi,w)=\langle f,w\rangle=0`$. Hence $`q_l(a\varphi+bw)=a^2q_l(\varphi)+b^2q_l(w)<0`$ for $`(a,b)\ne(0,0)`$. So $`\varphi,w`$ are linearly independent, and their span contains some $`v\ne0`$ with $`v(r_0)=0`$. Then $`q_l(v)<0`$ contradicts Step 1. ∎

**Where dimension two enters.** $`\varphi=X+cW`$ with $`r\varphi'\to0`$ exists because $`W_\infty=\lim rW'\ne0`$. If $`W_\infty=0`$, then $`W`$ itself would be a bounded element of $`E_0`$ with $`q_0(W)=0`$, and $`\varphi`$ would exist only if $`\langle f,W\rangle=0`$. The programs certify $`W_\infty\ne0`$.

## 7. The programs

**Reading.** I read all three programs three times, line by line, against the text. They compute what the text says.

* Each comparison is made with balls or with exact numbers, and every error bound is rounded in the safe direction. The first and the third program enclose the solution *before* the step on a complex disc (Lemma 8) and bound the Taylor remainder by Cauchy's estimate. The second program uses an a-posteriori bound (Lemma 10) and exact defects.
* No float enters a decision. A scan of the syntax trees finds no float constant and no float function; the clock is used for printing only.

**Runs** (Python 3.12.3, python-flint 0.9.0, FLINT 3.6.0).

* *Unchanged:* the outputs of the three programs and of the four test scripts are byte-identical to the files in the folder.
* *First program with other parameters* (bits, step, degree, $`R`$): (500, $`\varrho/16`$, 60, 24), (200, $`\varrho/4`$, 90, 24), (400, $`\varrho/12`$, 80, 32), (300, $`\varrho/8`$, 56, 16), (300, $`\varrho/8`$, 40, 20). All PASS, and all enclosures overlap.
* *Second program:* PASS with 500 bits, half the step and higher degrees, and with 400 bits, higher degrees and $`R=28`$. With 260 bits, lower degrees and $`R=20`$ one check fails honestly, (B') $`\int e^2e^rr\,dr\le\kappa_0/1024`$, because the bound for the part beyond $`R`$ is then too large. This is no contradiction.
* *Third program:* PASS with 200 bits, degree 40 and half the interval length, and with 64 bits and degree 20.

**Their programs with my arithmetic.** I replaced python-flint by my own module (intervals with integer end points, no library, a float operand raises an error) and ran `verify_sp2.py` and `verify_unique.py` unchanged: PASS (40 and 3 checks). In `verify_sp2.py` the steps, the intervals for the zeros and the values are the same; in `verify_unique.py` only the subdivision differs (8, 220 and 40 intervals instead of 8, 256 and 63). So the result does not depend on FLINT/Arb. Separately, 3.5 million random containment tests of python-flint gave no failure.

**My own program for all five problems (rigorous; different method).** `own_validated.py` shares no code with the audited programs:

* intervals $`[a,b]\cdot2^{-340}`$ on Python integers, rounded outwards;
* variable $`t=\log r`$, first-order system for $`e^{-r},Q,rQ',r^lW,r^lX`$ and the integrals;
* start on $`[0,\frac18]`$ by a contraction in the sup norm;
* steps with Picard–Lindelöf boxes on the real line and the Lagrange remainder of the Taylor formula;
* for $`l=0`$, the limit of $`rW'`$ from the constant Wronskian with the solution $`J\to1`$ at infinity.

Results for $`\delta=\frac1{20}`$ (all certified):

| | quantity | `verify_sp2.py` | my program |
|---|---|---|---|
| (A) | zero of $`W`$ | one, in (5/4, 81/64) | one, in (1.2629, 1.2630) |
| | $`\lim rW'`$ | −0.211928362 ± 2.50e-10 | [−0.21192836191, −0.21192836175] |
| | $`\langle\varphi,f\rangle`$ | −0.43330058 ± 8.54e-9 | [−0.433300588539, −0.433300580932] |
| (B) | zero of $`W`$ | one, in (71/32, 9/4) | one, in (2.2453, 2.2454) |
| | $`\lim rW'`$ | −1.031410282 ± 2.88e-10 | [−1.03141028207, −1.03141028171] |
| | $`\langle\varphi,f\rangle`$ | −0.44353 ± 6.49e-6 | [−0.443527920149, −0.443523510029] |
| (C) | zero of $`W`$ | one, in (33/16, 67/32) | one, in (2.0865, 2.0866) |
| | $`\lim W`$ | −0.23206991416 ± 5.97e-12 | [−0.23206991416556, −0.23206991415403] |
| | $`\langle\varphi,f\rangle`$ | −2.43574 ± 2.03e-6 | [−2.435738982937, −2.435737975811] |
| (D) | zeros; $`\lim W`$ | none; 0.25189986967 ± 7.07e-12 | none; [0.25189986966293, 0.25189986967570] |
| (E) | zeros; $`\lim W`$ | none; 0.13876320233 ± 2.29e-12 | none; [0.13876320232884, 0.13876320233229] |

*Second program* ($`\delta_1=\frac{261}{5120}`$, and $`g=20f`$ in (B'), hence the factor 400):

| | `verify_sp2_second.py` | my program |
|---|---|---|
| (A') | [−0.426622936, −0.426622932] | [−0.426622938613, −0.426622930947] |
| (B'), divided by 400 | [−0.44129335, −0.44129309] | [−0.441295428450, −0.441291018833] |
| (C') | −2.42394232 | [−2.423942830481, −2.423941824103] |

*$`\delta=0`$:* my program gives −0.65343426, −0.557983 and −3.0797547. This agrees with Table 1 of the text, with $`K_{11}=-0.65343`$ and $`J_{11}+0.7J_{12}+0.1225J_{22}=-0.55795`$ from [YRZ, Table 27], and with −3.1 in [FMR, Table 5].

**My own check of Section 8 (rigorous; same method).** (a), (b), (c) are certified on $`[0,\frac1{20}]`$, $`[\frac1{20},\frac14]`$, $`[\frac14,\frac12]`$ with 8, 32 and 40 intervals and smallest margins 0.0244, 0.0160 and 0.0036. Correction 15 is right: the smallest margin in (b) is about 0.01606.

**Spot check of the second program (not a proof).** Its polynomials and all its error bounds were compared at random points with a solution of 90 digits. No violation was found: neither of the bounds for $`Q`$ and the potentials, nor of the 3120 tested supersolution inequalities, nor of the defect bounds, nor of Lemma 12 beyond $`r=24`$.

## 8. Attempts to break the statements (numerical evidence, not proof)

**Critical $`\delta`$.** Finite elements know only the quadratic form, the weight and the linear condition. The programs know only zeros and signs. If the theory is right, the certified data must change sign exactly at the best constant found by finite elements. They do, in all five problems:

| problem | my certified signs change between $`\delta=`$ | best constant (finite elements) |
|---|---|---|
| (A) | 0.0845 and 0.0847 | 0.0846 |
| (B) | 0.2346 and 0.2349 | 0.2347 |
| (C) | 0.2850 and 0.2854 | 0.2852 |
| (D) | 0.3357 and 0.3361 | 0.3359 |
| (E) | 0.3434 and 0.3438 | 0.3436 |

This tests the whole chain: the signs in Lemmas 4–6, the potentials, the right sides and the sectors.

**Wrong conditions.** For $`L_2`$, $`l=0`$, with the condition $`(w,Q_1+cQ_2)=0`$, the best constant is positive for $`c=0.2,\,0.3,\,0.35,\,0.4,\,0.5`$ and negative for $`c=0,\,0.1,\,0.7,\,1`$. The number $`J_1+2cJ_3+c^2J_2`$ has the opposite sign in all nine cases, as Lemma 6 predicts.

**Wrong potential.** With $`V_1`$ in place of $`V_2`$ the form in the sector $`l=1`$ is negative without a condition (−0.599). So the assignment of the factors 3 and 1 matters, and it is right in all programs.

**Functions that do not decay.** For $`w=1`$, $`(\log(2+r))^{1/3}`$ and $`\lvert\log(r/40)\rvert^{1/3}`$ the identity $`B_0(\varphi,w)=\langle f,w\rangle`$ holds up to $`4\cdot10^{-12}`$ in (A) and (B).

**The whole statement.** With the four conditions of Theorem 1 the best constants are about 0.0846 for $`H_1`$ and 0.235 for $`H_2`$. With all eight conditions the best constant is about 0.276. All are larger than $`\frac1{20}`$.

I found no constant that is used before it is chosen, no hidden smallness or genericity assumption, and no sentence that claims more than is proved, except the wording in findings 3 and 5.

## 9. What I did not check

* The source code of FLINT/Arb, the Python interpreter and the hardware. The second program, my replacement module and my own program do not use FLINT/Arb.
* The proofs in [Ano], [Per] and in Kwong's paper [Kw]; I read [Ano] and [Per] only in part, and [Kw] not at all. The proof needs none of them.
* The unpublished erratum to [FMR]. It is not available; Corollary 2 is the statement as printed in [FMR].
* The rest of `STABILITY-2D-v1.md`.
* My own programs have been read only by me.

## 10. Files

The programs and outputs are in `checks/spectral-property-2d-audit`:

* `own/`: `own_validated.py`, `own_unique.py` (rigorous); `critical_delta.py` (certified signs for other $`\delta`$); `fem_check.py`, `fem_wrong.py`, `second_derivation_test.py` (non-rigorous); outputs;
* `shim/`: my replacement of python-flint, its self-test, and the outputs of the two ball programs with it;
* `var/`, `sem/`, `ast/`, `spot/`: other parameters, tests of python-flint, scan for floats, spot check. (A test of the list of corrections is not included.)

**References** (read at the places cited): [FMR] G. Fibich, F. Merle, P. Raphaël, Physica D 220 (2006), 1–13. [YRZ] K. Yang, S. Roudenko, Y. Zhao, arXiv:1712.07647v2. [Ano] doi:10.5281/zenodo.25575538, version 0.1.0-candidate, 23 December 2026. [Per] M. Perreault, doi:10.5281/zenodo.25619397, version 1.0.1, 25 December 2026. Not read: [Kw] M. K. Kwong, Arch. Rational Mech. Anal. 105 (1989), 243–266.
