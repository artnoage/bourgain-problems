*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in finding the proof. No human has checked it. The object is the first version of `NOTE-TILDE-PROBLEM-SHORT-PROOF.md` (sha256 55e2433a655fddea69dd99037f101f5dbef30eeb89bd62c0e7c6300a66bc0e74), not the published one; the quotations and the numbers of the lines and of the remarks refer to it. The verdict is VALID WITH MINOR FIXES: no gap; no statement, constant or step of a proof has to be changed; the list of the parts that this proof and the first one have in common was incomplete (M1). All corrections and the optional addition O1 were carried out, some of them in other words; Remark 3 of the published text goes back to O1, and the second paragraph of Remark 2 to a later proposal of the same agent. The published version has other changes that this report does not cover; for them see `AUDIT-TILDE-PROBLEM-SHORT-PROOF-3.md`. The scripts of the numerical tests are not published. sha256 of the original report: c2e64ad8e15d2b3230909bce1ef43a8351fbc6d511f22558fa6eead0dd6360bd.*

# Report 2 on the first version of `NOTE-TILDE-PROBLEM-SHORT-PROOF.md`

31 December 2026. Text: the first version, 200 lines, sha256 `55e2433a655fddea69dd99037f101f5dbef30eeb89bd62c0e7c6300a66bc0e74`. Line numbers refer to this version.

## Verdict: VALID WITH MINOR FIXES

I found no gap. No statement, constant or step of a proof has to be changed. The Theorem is proved completely in two ways: with Theorem P (quoted from Pisier), and through Section 6, where the only quoted results are Theorem R and the kernels of [T], Section 1, and standard theorems.

One statement about the proof is incomplete and should be corrected, because readers will rely on it: Remark 1 omits common parts (M1). The other points are additions and wording.

## A. Mathematical points

**M1. Section 7, Remark 1, line 186: the list of common parts is incomplete.**

Old:

```
The following parts are common to both proofs: Lemma 1; the duality and the comparison of volumes (Steps 1 and 4 in the proof of Lemma 2); the idea of the recursion in Proposition 4; and, if one uses Section 6 instead of Theorem P, the chain of points and Rider's theorem.
```

New:

```
The following parts are common to both proofs: Lemma 1; in the proof of Lemma 2 the duality (Step 1), the finite set $\mathcal G$ with its count (3.4) and the random choice of $g'$ (first half of Step 3), and the comparison of volumes (Step 4); the averaging argument which shows that the normalised indicator function of a ball of $\rho_A$ has large coefficients at most elements of *A*; the idea of the recursion in Proposition 4; the passage from $\Lambda'$ to Λ; and, if one uses Section 6 instead of Theorem P, the choice of levels, the small neighbourhoods, the chain of points and Rider's theorem.
```

Reason: the next sentences are "An error there would affect both proofs. The rest is different." But (3.4) is (5.2) of [T] word for word, with $`S'`$ in place of *S*, and the random elements $`Z_l`$ are the same. The averaging argument is Lemma 7 (b) of [T]. An error in the count (3.4) would affect both proofs.

**M2. Section 7, Remark 1, line 186: what is used from [T].**

Old: `the combination *g* in the proof of Lemma 2 is approximated uniformly on *G*, which needs`

New: `the combination *g* of Step 1 is approximated uniformly on *G* (Proposition 8 there), which needs`

Old: `So Sections 3, 4 and 8 of [T] are not needed for the Theorem.`

New:

```
So Sections 3, 4 and 8 of [T] are not needed for the Theorem, and neither is Section 6 there: the preliminary bound, which [T] takes from its Theorem 2, is (4.2) here. For the Theorem only the kernels of Section 1 of [T] and, in Section 6 of the present note, Theorem R (Section 9 of [T]) are used.
```

Reason: the old sentence is true, but not complete. In [T] the proof of Theorem 1 needs Theorem 2, for (7.1) there. This is a real simplification of the new proof.

**M3. Section 7, Remark 2, line 190, last sentence: right, but it is an equivalence.**

Old:

```
We do not know whether the exponent 2 in (7.1) can be replaced by 1 for all sets with (S); if so, the argument of Section 6 would show that all these sets are Sidon sets.
```

New:

```
For sets with (T) the exponent is 1: use Proposition 4 in place of Lemma 2 in this proof. So the exponent 2 can be replaced by 1 for all sets with (S) if and only if all these sets are Sidon sets; for if (7.1) holds for Λ with the exponent 1 and a constant $C\ge1$, then Corollary 5 (b) holds with $\Lambda\setminus\{0\}$ and $\frac32C$ in place of $\Lambda'$ and *D*, and Section 6 uses nothing else. This note does not answer this question.
```

Reason: the old sentence reads like a separate unknown point, but it is the question of Pigno and Saeki itself.

- *Exponent 1 gives Sidon.* Let $`|A|\ge2D=3C`$. Then $`\log(1/|U|)\ge|A|/C-1\ge\frac{2|A|}{3C}\ge\frac{|A|}{2C}=\frac{3|A|}{4D}`$, which is Corollary 5 (b).
- *Sidon gives exponent 1.* Sidon sets have (T). If $`|A|\ge2|\Phi|`$, then $`|A|\le4|A_1|\le4D\max(1,t)`$. If $`|A|<2|\Phi|`$, there is nothing to show.

**M4. Section 3, Step 3, before (3.5), line 75: say that $`𝒢`$ does not depend on *p*.**

Old: `We claim: *there is $g'\in\mathcal G$ with*`

New: ``The sets $\mathcal Z$ and $\mathcal G$ depend only on $S'$, δ and *k*, not on *p* (the set $S_0$ does depend on *p*). We claim: *there is $g'\in\mathcal G$ with*``

Reason: the union in Step 4 and (3.6) need one finite family for all $`p\inℬ`$. This is true. But because the new reduction to $`S_0`$ depends on *p*, it is the first thing a reader will doubt.

**M5. Section 6, end of the proof of Lemma 6, line 157 (trifle).**

Old: `and $\theta\le1$ because $H(1,\dots,1)\le bN$.`

New: `and $\theta<1$, since we may take $\kappa_0\le1$.`

Reason: the old reason assumes that a set *B* as in the lemma exists. With $`\kappa_0\le1`$, $`D\ge1`$ and $`M\ge1`$ one has $`\theta\le\theta_1=\frac{\kappa_0}8\sqrt{3/(8D)}<0.08`$.

**O1 (optional addition after Corollary 5).** The estimate of Proposition 4 characterises Sidon sets. Let $`\Lambda'`$ have the Sidon constant *C*. For $`A=\{\lambda\in\Lambda':|\hat V(\lambda)|\ge\frac12\}`$, finite by (1.1), choose *p* with unimodular coefficients on *A*. Rudin's inequality with $`q=\max(2,t)`$ gives $`\frac12|A|\le\|p\|_q\|V\|_{q'}\le BC\sqrt q\,|A|^{1/2}e^{t/q}`$ with an absolute constant *B*, so $`|A|\le8e^2B^2C^2t`$ for $`t\ge1`$. So this direction is known (Rudin); the new content is that (T) gives the estimate.

## B. Wording

**W1. Lines 70 to 80: $`g_1`$ has two meanings.** In Steps 2 and 3 it is the part of *g* with $`\chi\in S'`$; in Step 4 it is one of $`g_0,\dots,g_3\in𝒢`$. Write $`g_*`$ for the first one: in line 70 (`Let $g_1$ be the sum`), in (3.3), and in lines 77 to 80 (`Its expectation is $g_1$`, and every `g_1-g'`).

**W2. Line 11: $`c_0(\Lambda)`$, $`A(\Lambda)`$ and $`\tilde A(\Lambda)`$ are not defined.** After the statement of (T) add: `Here $c_0(\Lambda)$ is the space of all functions φ on Λ such that $\{|\varphi|\ge\varepsilon\}$ is finite for every $\varepsilon>0$.`

Old (line 13): `This is the property $A(\Lambda)=\tilde A(\Lambda)$;`

New: `With $A(\Lambda)=\{\hat f|_\Lambda:f\in L^1(G)\}$ and $\tilde A(\Lambda)=\{\hat\mu|_\Lambda:\mu\in M(G)\}\cap c_0(\Lambda)$ this is the property $A(\Lambda)=\tilde A(\Lambda)$;`

**W3. Line 5 (Summary).**

Old: `with $\|V\|_\infty\le e^t$ and show`

New: `with $\|V\|_\infty\le e^t$, $t\ge1$, and show`

Old: `Section 6 contains a direct proof of this last step.`

New: `Section 6 contains a direct proof of this last step; it uses Rider's theorem, which is proved in [T], Section 9.`

Reason: without this a reader may think that the text is complete in itself.

**W4. Line 23 (Plan).**

Old: `for all probability measures ν whose Fourier coefficients are small on finitely many translates of $-\Lambda\cup\{0\}$.`

New: `for all *p* with spectrum in Λ outside a finite set, and all probability measures ν whose Fourier coefficients are small on finitely many translates of $-\Lambda\cup\{0\}$, except at 0.`

**W5. Line 192 (Remark 3).**

Old: `with a smaller constant $c_1$.`

New: `with the smaller constant $c_1$ in place of $c_*$; so the hypothesis here is stronger, and the statement is contained in that remark.`

**W6. Line 197: title and place of Pisier's paper.** The announcement cites it as "Condition d'entropie …, to appear". It was published as G. Pisier, *Conditions d'entropie et caractérisations arithmétiques des ensembles de Sidon*, in: Topics in modern harmonic analysis, Vol. I, II (Turin/Milan, 1982), Ist. Naz. Alta Mat. Francesco Severi, Rome, 1983, 911–944 (MR 748887). Source: the reference list on the AMS page of the announcement, as shown by a search engine.

**W7. Line 196.** Write `version 2, 31 December 2026` for [T], as in its header. (Added for the publication: the public file of [T] has no version number; its date is 30 December 2026.)

## C. The six points, with the recomputation

**1. Lemma 2: correct.**

- *Step 1.* The sets $`\{|\hat\nu(\chi)|\le\delta\}`$ and $`\{\mathrm{Re}\int p\,d\nu\ge2c_1\}`$ are weak* closed in the compact set Δ, so a finite $`S_0`$ exists. $`\nu\mapsto\inf_aL(\nu,a)`$ is upper semicontinuous, so its maximum is attained and is strictly less than $`2c_1`$. Therefore an *a* with $`\max_\nu L(\nu,a)\le2c_1`$ exists although the infimum over *a* need not be attained. If $`S_0`$ or $`S'`$ is empty, everything remains true.
- *Step 2.* The terms with $`\chi\notin S'`$ give at most $`\frac{2c_1}\delta\cdot\frac\delta2=c_1`$. The sum is $`3c_1`$.
- *Step 3.* The numbers $`\mathrm{Re}\,Z_l(x)`$ have range $`2\beta`$. Hoeffding gives $`\exp(-2kc_1^2/(2\beta)^2)`$, and $`\beta^2=8c_1^2/\delta^2`$ makes this $`e^{-k\delta^2/16}`$. The condition on *k* gives $`e^{t-k\delta^2/16}\le\delta/6`$, and $`2\beta\delta/6=\frac{2\sqrt2}3c_1<0.95\,c_1`$. The sum is $`5c_1`$. The bound $`V\le e^t`$ is used only on *E*; on the complement $`V\ge0`$ and $`\int V=1`$ suffice. The number of values of $`g'`$ is finite, so Fubini is harmless.
- *Step 4.* $`5\sqrt2\,c_1=\frac12e^{-2}`$, so $`\mathrm{vol}\,K_0\le4^{-n}e^{-4n}\mathrm{vol}\,ℬ`$. The factor $`4^{-n}`$ cancels the one from *T*, and $`n\le\log|𝒢|`$.
- *(3.7).* $`g_j*V`$ has its spectrum in $`-S'`$, which does not contain 0, and $`\sum|b_\chi|\le\beta`$ because $`|\hat V|\le1`$. So the means of translates tend to 0, and the inclusion $`\overline K\subset(1+\frac{\beta\varepsilon}{5c_1})K_0`$ is right.

**2. Lemma 3 and Step 2 of Proposition 4: correct.**

- $`\int V(x-y)\chi(x)\,dx=\chi(y)\hat V(-\chi)`$, and $`\mathrm{Re}(\zeta w)`$ has the variance $`|w|^2`$; so the formula for the increments is right. The minimum over λ is $`(2t|𝒜|)^{1/2}`$. $`C_0=2/\kappa_0^2`$. For $`t=0`$ the lemma is trivially true.
- $`(\eta\rho)^{-2}=256\,\delta^{-2}`$; $`2\pi/26<\frac14`$; $`26<e^4`$ and $`t\ge1`$ give $`C_3`$.
- For two points of one cell the $`\rho_{𝒜}`$-distance is at most $`\frac14`$, so the translated cell lies in *U*. The mean of $`|\lambda(x)-1|^2`$ is at most $`2\cdot\frac1{16}+2\cdot\frac1{16}=\frac14`$, the mean of $`1-\mathrm{Re}\,\lambda(x)`$ is at most $`\frac18`$, and Chebyshev's (Markov's) inequality gives the value $`\frac12`$ for at least $`\frac34|L|`$ elements. These λ are in $`\Lambda'`$, so $`F(C_3t)`$ is the right quantity.

**3. The recursion: correct.**

- $`k\le C_2t`$ with $`C_2=16\delta^{-2}(1+\log(6/\delta))+1`$, and (4.2) holds with $`C_4=C_2(2+\log(17\delta^{-2}))`$.
- $`4|S'|/t\le4|\Psi|(\frac43a^3z+|\Phi|+1)`$ because $`t\ge1`$.
- The negation of the claim is used correctly, and $`a^{3i}`$ against $`a^{2i}`$ is a contradiction because $`F(t_0)>0`$ and $`a>1`$.
- (4.3) contains only $`C_2,a`$ (functions of δ), $`|\Phi|`$ and $`|\Psi|`$. $`C_4`$ does not enter *D*. The constant *D* does not depend on the group.

**4. Corollary 5 and condition (v): correct.**

- (a) For $`|A|\le D`$: $`\frac12|U|-(1-|U|)\le0`$ gives $`|U|\le\frac23`$. For $`|A|>D`$: $`e^{-1}<\frac23`$.
- (b) $`\frac34|A|\ge\frac32D>D`$, so the maximum is the logarithm.
- I read the text of p. 88 of the announcement in the index of a search engine. Theorem 1 there assumes that Λ does not contain 0. The Proposition says that its conditions are also equivalent to "(v) There are numbers α > 0 and ρ < 1 such that, for any finite subset A of Λ, we have" $`m(\{t\in G:\inf_{\lambda\in A}\mathrm{Re}\,\lambda(t)>\rho\})\le2^{-\alpha|A|}`$. The announcement itself says that (v) ⇒ (i) answers Problem 8.3 of an earlier paper, and that the proof is in the paper of W6. (a) gives (v) with $`\rho=\frac12`$, $`\alpha=D^{-1}\log_2\frac32`$. The indexed text does not show clearly whether the inequality is strict; this does not matter (take a smaller α for $`A\ne\emptyset`$).

**5. Section 6: correct.**

- *Lemma 6.* $`\log K\ge\frac{3N}{4D}-\frac{3N}{8D}=\frac{3N}{8D}`$, and the increments are at least $`\frac{b\sqrt N}4`$. *H* is convex and even in each variable, so it is nondecreasing on $`[0,\infty)^B`$. The splitting at *M* and $`H(M,\dots,M)=M\,H(1,\dots,1)`$ are right.
- *Levels.* $`2D\sum_{l\ge l_0}2^{-l}=4D\,2^{-l_0}\le8D\,ℰ`$, so $`C_5=8D+\frac{5(1+r)}{4\theta}`$ is right. Every $`Q_j`$ has $`n_j\ge2D`$, so Lemma 6 can be applied to it.
- *Neighbourhoods.* $`a_{ij}\le8\cdot2^{j-i}/\varepsilon`$. The sum tends to 0 for $`r\to\infty`$ and contains only *D*, so $`r=r(D)`$ exists; for example $`r=64`$ is enough for $`D=1`$, $`\theta=10^{-3}`$.
- *Chain.* $`\theta-2\varepsilon=\frac45\theta`$. The independence of $`x_{j-1}`$ and $`\omega^{(j)}`$ and the direction of the inequality $`|\gamma(v_i)-1|\le2^{j-i}\varepsilon`$ for $`\gamma\in Q_j`$, $`i>j`$, are right.
- I read the proof of Theorem R in [T] once more; it is correct, and with $`\varrho=1/C_5`$ it gives $`4C_5^4`$.

**6. Section 7.** Remark 1: see M1 and M2. Remark 2: (7.1) is proved completely ($`|A|\le2|A'|\le4|A_1|`$, $`C\ge2|\Phi|`$ for the small sets; Lemma 2 is needed here with infinite $`S=\Gamma\setminus\{0\}`$ and with $`t\ge0`$). The step to $`q(A)^2`$ is right: $`\{\rho_A<\frac12\}\subset\{\rho_A\le\frac12\}`$ and $`q(A)\ge1`$. The last sentence is right; see M3. Remark 3: proved, and the constant depends only on δ ($`|\Phi|=0`$, $`|\Psi|=1`$, $`S=-E`$). The bound $`F(t)\le|E|`$ is enough, and (4.2) holds here as well.

**Lemma 1 (changed details only).** The new $`m_J`$ and the bound $`\frac{7c}8-\frac c8`$ are right. Sections 5 (adding finitely many elements) and 1 are right.

## D. The cited places of [T]

All contain what the text says:

| Cited | Found in [T] |
|---|---|
| Theorem 1; other definitions of $`\tilde A(\Lambda)`$; kernels | Section 1 |
| Lemma 1, for (S) and for (T) | Section 2 |
| entropy estimate; Corollary 6 (open ball $`\rho_T<\eta`$) | Section 3 |
| kernel with small spectrum | Section 4 |
| Theorem 2 | Section 1, proof in Section 6 |
| Remark 4 (finite form, constant $`c_*=e^{-2}/(3\sqrt2)>c_1`$) | end of Section 7 |
| Lemma 10 and the chain of points | Section 8 |
| Theorem R, with $`4\varrho^{-4}`$ | Section 9 |
| history; sources and attributions | Sections 10 and 11 |

## E. Numerical tests (not part of any proof)

- All constants above were recomputed.
- On $`ℤ/240`$: the formula for the increments and the upper bound in Lemma 3 (12 random densities), Step 2 of Proposition 4 (4000 random cases), and the inequality $`\max\mathrm{Re}((g_1-g')*V)\le c_1+2\beta e^t|E|`$ (300 cases, with $`c_1`$ scaled to 1). No violation.
- On $`ℤ/48`$: (3.7) for $`n=1`$ (60 random cases, 32 of them with nonempty *K*). No violation.

## F. Not checked

- Pisier's proof of (v) ⇒ (i); it was not available. The AMS file of the announcement was not accessible to me either; I saw only its indexed text. Section 6 does not depend on it.
- The standard theorems (Sion, Hoeffding, Brunn–Minkowski, Sudakov, Rudin's inequality in O1) were used as quoted.
- The statements on history and literature in Sections 10 and 11 of [T], and whether the new route or Lemma 3 is in the literature.
- The rendering on GitHub.
- I did not read the other report. This report refers only to the first version.
