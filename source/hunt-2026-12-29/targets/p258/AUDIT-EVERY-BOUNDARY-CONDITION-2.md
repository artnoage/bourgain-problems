*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-EVERY-BOUNDARY-CONDITION.md` (now in three files), Sections 3.1 to 3.5. The verdict is VALID for every numbered statement and VALID WITH MINOR FIXES for the part as a whole; no error and no gap was found. F1 (also at the beginning of Section 3), O1 and O2 are carried out in the published version; in particular the proof of Proposition 3.8 has the shorter computation of O2. Section 5 contains second derivations of the step from the energies to the boundary conditions, of Proposition 3.6 and of the spectral gap for Proposition 3.8, the last one with an explicit constant; nobody else has checked this section. Line numbers refer to the audited version. There Section 1 begins in line 21, Section 2 in line 49 (2.1: 54, 2.2: 76, 2.3: 122, 2.4: 141), Section 3 in line 163 (3.1: 175, 3.2: 202, 3.3: 226, 3.4: 242, 3.5: 310, 3.6: 374, 3.7: 395), Section 4 in line 473, Section 5 in line 534, Section 6 in line 591, Section 7 in line 613 and Section 8 in line 637. sha256 of the original report: 905bbde8fc9d0cebfb3b32bfdf83b347e60fdeecde10ce42b3e9d532cf882819.*

# Audit 2 of "Moebius Schroedinger operators II": Sections 3.1 to 3.5

Object: the audited version of `NOTE-EVERY-BOUNDARY-CONDITION.md`, 106527 bytes, sha256 `23f8bfbed7c8a43650d631de401c9a86e1379070e9aebee46ac479a16ce562a4`.

Audit of 31 December 2026 (UTC) by an AI agent (Grok Bot using Grok Build). I read the whole text once and Sections 3.1 to 3.5 four times, line by line, and derived every step and every constant again. I wrote down my own opinion and the first form of the second derivations before I opened any source. I did not open any report of other AI agents on this text. Line numbers are those of the audited version.

## 1. Outcome

**Sections 3.1 to 3.5 as a whole: VALID WITH MINOR FIXES. Every numbered statement: VALID.**

I found no mathematical error and no gap, so nothing had to be repaired. The one fix that I recommend concerns a reference in the comment after Theorem 3.3 (F1). No theorem, hypothesis, estimate or constant changes. No constant is used before it is chosen, and no genericity or smallness assumption is used without being stated.

Theorem 3.3 is proved as stated: for $`V=\lambda\mu^2`$, every $`\lambda\ne0`$ and *every* $`t`$ the spectral measure is carried by a set of dimension 0, and outside one set of $`t`$ of dimension 0 there is pure point spectrum with the exact rate $`-L(E)<0`$ for every eigenfunction. I derived Proposition 3.6 and the step from the energies to the boundary conditions a second time in another way, and for Proposition 3.8 the spectral gap (Section 5). I found no counterexample to any statement.

## 2. Findings

**F1. Line 199, comment after Theorem 3.3. Minor, recommended. Reference only.**
"By Proposition 3 the set $`𝒯_{\mathrm{exc}}`$ is not empty" is said for $`V=\lambda\mu^2`$. But Proposition 3 of version 1 is stated for $`H_t=\Delta+\lambda\mu+t\langle\delta_1,\cdot\rangle\delta_1`$ only (this is the definition of $`H_t`$ in Section 1 there). Its proof works for every potential of Theorem 2, and Theorem 3 of the paper is stated for all of them. So the assertion is true and only the reference is too narrow. (The author knows this: a list of corrections of the author makes the same generalisation and says that it was not in the published first note.) Corrected text:

> By Theorem 3 of the paper (Proposition 3 for all potentials of Theorem 2) the set $`𝒯_{\mathrm{exc}}`$ is not empty; it even contains a dense $`G_\delta`$ set (see also Corollary 3.15).

**O1. Line 190, Theorem 3.3. Optional.**
"the Lyapunov exponent of the Mirsky measure (the limit measure of $`V`$)": the limit measure is the image of the Mirsky measure under multiplication by $`\lambda`$, as Lemma 2.3 says. Possible text: "the Lyapunov exponent of the limit measure $`\nu`$ of $`V`$ (the image of the Mirsky measure under multiplication by $`\lambda`$, Lemma 2.3)". Line 25 has the same short form.

**O2. Lines 293 to 298, proof of Proposition 3.8. Optional, a shorter form of the key identity.**
The matrices $`S`$, $`h`$ and $`P_Y`$ are not needed. For the three positions $`j-1,j,j+1`$ of the zero the product over $`B_i`$ is $`QA(\lambda)A(\lambda)P`$, $`QA(\lambda)A(0)P`$, $`QA(0)A(\lambda)P`$ with the same $`P`$ and $`Q`$. Since $`A(\lambda)^{-1}A(0)=N`$ and $`A(0)A(\lambda)^{-1}=N'`$, the sum of the three operators is $`\pi(QA(\lambda))\,(1+\pi(N')+\pi(N))\,\pi(A(\lambda)P)`$. So its norm is at most $`3(1-\kappa)`$, and one sees at once that $`E`$ plays no role.

Corrected texts for F1 and O1 are given above.

## 3. Verdicts, and on what the constants depend

| Statement | Verdict | Constants |
|---|---|---|
| Theorem 3.1(a) | VALID | $`Q_t`$ depends on $`t`$, $`V`$ and the sequence $`(N_j)`$ |
| Theorem 3.1(b) | VALID | $`c_1`$ on $`I,\varepsilon,V`$ |
| Theorem 3.2 | VALID | $`\lambda_0,C`$ absolute; $`\lambda_0=62`$, $`C=125`$ are possible |
| Theorem 3.3(a) | VALID | – |
| Theorem 3.3(b) | VALID | the carrier is $`𝒳`$ and the eigenvalues of $`H_t`$ |
| Theorem 3.3(c) | VALID | $`𝒯_{\mathrm{exc}}`$ on $`\lambda`$ |
| Lemma 3.4 | VALID | $`O_z`$ on $`z,C_0`$; $`k_\nu`$ on $`\nu`$, not on $`t`$ |
| Lemma 3.5 | VALID | 10, universal |
| Proposition 3.6 | VALID | (E3) universal; $`C_E`$ on $`E,\alpha,\nu`$ |
| Lemma 3.7 | VALID | $`\kappa`$ only on $`\lambda`$ |
| Proposition 3.8 | VALID | $`n_0`$ absolute; $`c`$ on $`\lambda`$, not on $`E`$ |
| Lemma 3.9 | VALID | 10, universal |
| Lemma 3.10 | VALID | – |
| Lemma 3.11 | VALID | the exceptional set on $`V`$ |
| Remark at the end of Section 3.5 | VALID | – |
| **Sections 3.1 to 3.5** | **VALID WITH MINOR FIXES** | F1 |

**Order of the choices.** Theorem 3.2: $`\lambda_0`$, then $`E`$, then $`r=|\lambda|^{-1/2}`$, $`s=0.08`$. Proposition 3.6: $`\alpha`$, then $`S_\alpha`$, then $`E`$ and $`K_E`$, then $`r=n^{-1/\alpha}`$. Proposition 3.8: $`n`$, then the primes, $`G`$ and $`b`$; $`\kappa(\lambda)`$ is fixed before $`n`$ and $`E`$. Lemma 3.11: $`C`$ before $`N\to\infty`$ in Step 1; $`I,\varepsilon,\alpha`$ before $`r_N,N_k`$ in Step 2. There is no circle.

## 4. Record of the check, in eight groups (a) to (h)

**(a) Lemma 3.4.** For $`\mathrm{Im}\,z\ne0`$ each cut is a perturbation of rank 2 and norm 1, and both resolvents have norm at most $`1/|\mathrm{Im}\,z|`$. So a cut changes $`\log|\det|`$ by $`O_z(1)`$, and the average over the $`n`$ positions of the blocks has the error $`O_z(1/n)+O_z(n/N)`$. The order of the limits is right: $`N_j\to\infty`$ with $`n`$ fixed, then $`n\to\infty`$. The moments see $`t`$ and the right end only in $`O(m)`$ diagonal entries, so $`k_\nu`$ does not depend on $`t`$. Both sides are subharmonic: the left side is a potential, and $`L_\nu`$ is the decreasing limit of the subharmonic functions $`2^{-k}\ell_{2^k}\ge0`$. The value of a subharmonic function at a point is the limit of its means over small discs. So equality almost everywhere in $`ℂ`$ gives equality at every point, in particular at every real $`E`$. Only shift invariance is used, not ergodicity.

**(b) Theorem 3.1(a).** $`\varphi_t(N+1,E)=\det(E-H_{t,[1,N]})`$ is correct. For fixed $`t`$ all counting measures live on $`[-2-C_0-|t|,2+C_0+|t|]`$, as [Si, Theorem A.7] requires, and convergence along $`(N_j)`$ is enough. The exceptional set is Borel, because both sides are Borel functions of $`E`$. From $`\int\varphi_t(n,E)^2d\rho_t=1`$ one gets $`|\varphi_t(n,E)|\le C(E)n`$ for $`\rho_t`$-almost every $`E`$ and *every* $`t`$. A Borel set of capacity 0 has dimension 0 by Frostman's lemma.

**(c) Theorem 3.2.** Lemma 3.5 is applied to $`k_\nu`$ itself. So $`𝒵_\nu`$ itself is covered, and no limit of covers is taken. The worst case is $`q=a=6/\pi^2`$, with $`1-\frac32a=0.0881>0.08`$. For $`\lambda\mu^2`$ one of the intervals $`J_\pm`$ has mass 0; this does no harm. The factor 10 in Lemma 3.5 is right (fivefold intervals of length $`10\rho`$, $`10^\alpha\le10`$). The order $`r^\alpha/(\alpha s)`$ cannot be improved: take $`1/(\alpha s)`$ distant atoms of equal mass.

**(d) Proposition 3.6.** (E3) is uniform in $`E\inℝ`$, $`0<r\le1`$, $`n\ge1`$ and $`\nu`$. I checked $`3r^{-2}`$, $`\frac{r^2}5`$, $`15\sqrt2=21.2\le22`$ and $`22r^{-4}\le(2/r)^5`$. $`C_E`$ is not uniform in $`E`$, and nothing of this kind is claimed. There is no passage to a limit measure that could fail, because everything is formulated for $`\nu`$: $`f_n=\int\log|D_w(z)|d\nu_n`$ is superadditive up to $`\log(5r^{-2})`$. The exceptional set $`S_\alpha`$ depends only on $`k_\nu`$. (b) follows from (a) with $`\alpha=1,\frac12,\frac13,\dots`$

**(e) Proposition 3.8.**

- *Independence.* If $`x`$ is uniform modulo $`\prod_{p\le y}p^2`$, the residues of $`-x`$ modulo $`p^2`$ are independent and uniform by the Chinese remainder theorem. Then $`y\to\infty`$.
- *At most one zero per prime.* Right, because $`p^2>n`$ for $`p\in𝒫`$. Each $`p`$ hits the window with probability $`n/p^2\in[\frac14,1)`$.
- *Number of primes.* Chebyshev's theorem gives $`G\ge c_1\sqrt n/\log n`$, and $`H\le2\sqrt n`$ gives $`b\ge4n/H\ge2\sqrt n`$.
- *Conditional law.* The chosen prime $`p(i)`$ is a function of the $`\beta(p)`$ alone. So, given $`𝒢`$, the $`Y_i`$ are independent and uniform on the $`B_i`$. $`\eta^\circ`$ and the property "good" are $`𝒢`$-measurable.
- *Every energy.* No theorem on random products is quoted. The proof uses only the norm of a product of operators and Lemma 3.7. The energy cancels in $`A(\lambda)^{-1}A(0)=N`$ and $`A(0)A(\lambda)^{-1}=N'`$. So $`E=0`$, $`E=\pm2`$, $`|E|>2`$ and all special rotation numbers are included.
- *Sparse zeros.* There are about $`\sqrt n/\log n`$ random factors. The bound is of this size, and it is not a bound for $`L(E)`$. The text claims no more.
- *Numbers.* $`0.63`$, $`0.59`$, $`0.54`$, $`0.17`$ and $`b\ge40`$ are correct. $`1-3\kappa/50\le e^{-\kappa/20}`$.

**(f) Lemma 3.11 and the step from $`E`$ to $`t`$.** Step 1 needs that $`k_\nu`$ has no atoms. This follows from $`L_\nu\ge0`$ and Lemma 3.4. The error $`\frac4n+\frac{7n}N`$ is right for $`P_{N,n}`$ with $`0\le x<N`$. In Step 2 the exceptional set is, for each $`\alpha`$, a limsup set with summable $`\alpha`$-covers. The gaps between the $`N_k`$ are filled correctly.
The step from $`E`$ to $`t`$ is a direct argument (Lemma 3.9), with the proof of [DJLS, Theorem 5.2]. There is no map between $`E`$ and $`t`$, and none is needed. The control is the inequality $`\rho_t([E-\varepsilon,E+\varepsilon])\le2\varepsilon q/((t-p)^2+q^2)`$ with $`q\ge\varepsilon`$. It says that an interval $`I`$ of energies can carry a mass $`\ge s`$ of $`\rho_t`$ only for $`t`$ in an interval of length $`|I|/s`$ (see 5.1). $`𝒳`$ is Borel and $`t\mapsto\rho_t(𝒳)`$ is a Borel function. So $`𝒯_{\mathrm{exc}}`$ is Borel, as Frostman's lemma requires.

**(g) The rate and $`L(E)>0`$ for the same $`t`$.** An eigenfunction of $`H_t`$ does not vanish at 1, so every eigenvalue is an atom of $`\rho_t`$. If $`t\notin𝒯_{\mathrm{exc}}`$, then $`\rho_t(𝒳)=0`$, and *every* eigenvalue, without exception, lies outside $`𝒳`$. There the limit exists and $`L(E)>0`$. Lemma 3.10 gives both bounds for the eigenfunction, so $`-L(E)`$ is a limit and not only a limsup.

**(h) Search for a counterexample.** I found none.

- *Can $`L(E)=0`$ happen although $`\ell_n(E)`$ grows as in Proposition 3.8?* For other measures, yes. Take random concatenations of the words $`(v)`$ and $`(0,-v,0)`$, $`|v|>2`$, with probability $`\frac12`$ each. At $`E=0`$ we have $`A(v)^{-1}=A(0)A(-v)A(0)`$. So $`M_n`$ is, up to bounded factors, $`A(v)^S`$ with a simple random walk $`S`$. Hence $`L(0)=0`$, but $`\ell_n(0)`$ is of the order $`\sqrt n`$. So the growth alone gives dimension 0 and not $`𝒵=\emptyset`$. This is what the text claims, and it says that it does not know whether $`𝒵`$ is empty.
- *For* $`\lambda\mu^2`$ I looked for such energies on grids and at 300 special pairs $`(E,\lambda)`$ for which each of the two one-step matrices has finite order or is parabolic. There was no candidate (Section 6). A numerical search cannot exclude them: in the example above with $`v=3`$ the computed values are $`L(E)\approx0.47/\log\frac1{|E|}`$ for small $`E`$, so a zero of $`L`$ is nearly invisible on a grid.
- *Corollary 3.15.* A dense $`G_\delta`$ set of dimension 0 is no contradiction (Liouville numbers). For $`t`$ in the set of Corollary 3.15(b) the measure $`\rho_t`$ has no atoms in $`(-2,2)`$, and by (b) of the theorem it is carried there by $`𝒳`$. So $`𝒳`$ is uncountable in every subinterval of $`(-2,2)`$, and an exceptional set of energies cannot be avoided. Proposition 3.16 is compatible with the theorem, too: according to it $`\rho_0`$ is carried by $`𝒳\cup(ℝ\setminus𝒟)`$, which is a set of dimension 0.

## 5. Second derivations

I find Proposition 3.8, Proposition 3.6 and the step from $`E`$ to $`t`$ most critical. I had 5.1 and a first form of 5.2 before I opened any source.

**5.1. From $`\dim𝒳=0`$ to the statement on $`t`$, without Frostman's lemma.** Let $`I=[E-\varepsilon,E+\varepsilon]`$, $`-1/F_0(E+i\varepsilon)=p+iq`$, $`q\ge\varepsilon`$. If $`\rho_t(I)\ge s>0`$, then $`(t-p)^2\le2\varepsilon q/s-q^2\le(\varepsilon/s)^2`$. So
```math
\{t:\rho_t(I)\ge s\}\ \text{ lies in an interval of length }|I|/s.
```
Let $`\beta\in(0,1]`$, $`\gamma=\beta/(1+\beta)`$ and $`ℋ^\gamma(A)=0`$. Let $`a>0`$ and $`0<h<1`$. Cover $`A`$ by intervals $`I_i`$ with $`\sum|I_i|^\gamma<h`$, and put $`s_i=a|I_i|^\gamma/h`$, so that $`\sum s_i<a`$. If $`\rho_t(A)\ge a`$, then $`\rho_t(I_i)\ge s_i`$ for some $`i`$. So $`\{t:\rho_t(A)\ge a\}`$ is covered by intervals of the lengths $`|I_i|/s_i=\frac ha|I_i|^{1-\gamma}`$. As $`(1-\gamma)\beta=\gamma`$, the sum of their $`\beta`$-th powers is at most $`(h/a)^\beta h`$, which tends to 0 with $`h`$. Hence $`ℋ^\gamma(A)=0`$ implies $`ℋ^\beta(\{t:\rho_t(A)>0\})=0`$. For $`\beta>0`$ this is weaker than Lemma 3.9. For $`\dim A=0`$ it gives the same, and then no measurability in $`t`$ is needed. With $`A=𝒳`$ this is Theorem 3.3(c).

**5.2. Proposition 3.6 without determinants.** Extend $`\nu`$ to two-sided sequences. Let $`0<r=|\mathrm{Im}\,z|\le1`$, let $`u_\pm`$ be the solutions on $`ℤ`$ that decay at $`\pm\infty`$, $`\Psi_\pm(j)=(u_\pm(j+1),u_\pm(j))`$, and let $`W`$ be their Wronskian. The Green function $`u_-(k)u_+(l)/W`$, $`k\le l`$, is bounded by $`1/r`$. So three of the four products $`u_+(k)u_-(l)`$, $`k,l\in\{j,j+1\}`$, are at most $`|W|/r`$, and the fourth is at most $`2|W|/r`$. This gives $`|\Psi_+(j)||\Psi_-(j)|\le\sqrt7\,|W|/r`$ for all $`j`$. Let $`a_n=|\Psi_+(n)|/|\Psi_+(0)|`$; we have $`a_n\le\sqrt2/r`$. Expanding unit vectors in $`\Psi_\pm(0)`$ one gets
```math
\frac1{a_n}\ \le\ \|M_n(z)\|\ \le\ \frac{\sqrt7}r\Bigl(a_n+\frac1{a_n}\Bigr)\ \le\ \frac8{r^3a_n}.
```
$`\log a_n`$ is additive along the shift, so $`\int\log a_n\,d\nu=n\int\log a_1\,d\nu`$, and by these inequalities this is $`-nL(z)`$. Hence $`\ell_n(z)\le nL(z)+\log(8|\mathrm{Im}\,z|^{-3})`$. Now take the mean over the circle $`|z-E|=r\le1`$. $`\ell_n`$ is subharmonic, the mean of $`\log(1/|\sin\theta|)`$ is $`\log2`$, and Lemma 3.4 gives the mean of $`L`$:
```math
\ell_n(E)\ \le\ nL(E)+n\int_0^rk_\nu([E-\rho,E+\rho])\frac{d\rho}\rho+3\log\frac1r+\log64 .
```
If $`L(E)=0`$ and $`k_\nu([E-\rho,E+\rho])\le K\rho^\alpha`$, then $`r=n^{-1/\alpha}`$ gives $`\ell_n(E)\le\frac K\alpha+\frac3\alpha\log n+\log64`$. This is Proposition 3.6(a), with 3 in place of 5.

**5.3. Proposition 3.8 with an explicit gap.** By O2 it is enough to bound $`\|1+\pi(N)+\pi(N')\|`$. Let $`f`$ be a unit vector with $`\|\pi(N)f-f\|\le\delta`$, $`\|\pi(N')f-f\|\le\delta`$, and $`m=|f|^2d\sigma`$. Then $`|m(g^{-1}B)-m(B)|\le\delta`$ for $`g=N,N'`$ and every Borel set $`B`$. In the coordinate $`x=v_1/v_2`$ the map $`N'`$ is the translation by $`\lambda`$, and in the coordinate $`1/x`$ the map $`N`$ is the translation by $`-\lambda`$. Let $`J`$ be a half-open interval of length $`|\lambda|`$ in the coordinate $`x`$. Its first $`k`$ translates are disjoint, so $`k\,m(J)-\delta k(k-1)/2\le1`$, and $`k=\lceil(2/\delta)^{1/2}\rceil`$ gives $`m(J)\le(2\delta)^{1/2}`$. At most $`(2+|\lambda|)/|\lambda|`$ such intervals cover $`\{|x|\le1\}`$, and the same holds for $`\{|1/x|\le1\}`$. Together these sets are all of $`P^1`$. So
```math
1\le\frac{2(2+|\lambda|)}{|\lambda|}(2\delta)^{1/2},\qquad\text{i.e.}\qquad\delta\ge\delta_\lambda:=\frac{\lambda^2}{8(2+|\lambda|)^2}.
```
Hence $`\|1+\pi(N)+\pi(N')\|^2\le9-\delta_\lambda^2`$, and $`\kappa=\lambda^4/(1152(2+|\lambda|)^4)`$ is possible. The rest of the proof (conditional independence and Jensen's inequality) is as in the text. So the compactness argument in Lemma 3.7 can be avoided, and $`c(\lambda)`$ is explicit.

## 6. Numerical tests (evidence, not proof)

The programs and their outputs are in `checks/every-boundary-condition-2`.

| Statement | Test | Result |
|---|---|---|
| Lemma 3.4 | periodic potentials, real $`E`$ in bands, in gaps and at band edges | both sides agree up to the discretisation ($`6\cdot10^{-4}`$) |
| Lemma 3.5 | 300 random, Cantor type and heavy-tailed measures | at most 0.14 of the bound |
| (E3) | measures of period 1, 2, 17, 36, 900 | holds, difference at least 3.3 |
| Lemma 3.7 | lower bounds of the norm from Fourier truncations | 2.994, 2.976, 2.924, 2.803, 2.748, 2.558 for $`\lambda=0.25,0.5,1,2,3,10`$; always below 3 |
| Proposition 3.8, matrix identities | symbolic, all $`E,\lambda`$ | hold |
| Proposition 3.8 | $`\mu^2`$ in 300 random windows between $`10^{12}`$ and $`2\cdot10^{12}`$, $`n=2^4,\dots,2^{17}`$, $`\lambda=0.25,0.5,1,3`$, 16 to 18 energies for each $`\lambda`$ | $`\ell_n(E)\ge0.14\sqrt n/\log n`$ in all cases; for large $`n`$ the ratio grows |
| Proposition 3.8, last step | windows up to $`n=4\cdot10^6`$ | at least 98% of the $`B_i`$ are occupied and good (needed: 17%) |
| Lemma 3.9 and 5.1 | finite Jacobi matrices, Cantor type measures $`\tau`$ | at most 0.23 of (E4), 0.97 of 5.1 |
| 5.2 | 400 random potentials, $`10^{-3}\le r\le1`$ | holds |
| (E5) | $`\lambda\mu^2`$, $`\lambda=0.5,1,3`$, $`N=10^2,\dots,10^8`$, against $`N=3\cdot10^8`$ | distribution functions differ by at most $`0.21\,N^{-1/2}`$ on a grid of 400 energies |
| $`L(E)>0`$ for $`\lambda\mu^2`$ | grids for $`\lambda=0.1,0.25,0.5,1,2,3,6`$ | smallest slopes $`1.1\cdot10^{-5}`$, $`1.3\cdot10^{-4}`$, $`1.3\cdot10^{-3}`$, 0.012, 0.059, 0.110, 0.181; none within 3 standard errors of 0 |
| the same | the 300 special pairs of (h), $`N=3\cdot10^8`$ | all slopes at least 59 standard errors above 0 |
| the same, control | the same pairs, $`N=3\cdot10^7`$, double and quadruple precision | the slopes agree up to a relative error of $`5\cdot10^{-11}`$, so they are not caused by rounding errors (in the example of (h) rounding errors alone do cause a positive slope) |
| Example in (h) | $`v=3`$, exact walk at $`E=0`$ | $`𝔼\log\Vert M\Vert`$ between $`0.74\sqrt m`$ and $`0.82\sqrt m`$ for $`m`$ words; predicted limit $`0.768\sqrt m`$ |

Also $`V=0`$ agrees with Proposition 3.6: at $`E=\pm2`$ the measure $`k`$ has the exponent $`\alpha=\frac12`$ and $`\ell_n\sim\log n`$; inside $`(-2,2)`$ $`\ell_n`$ is bounded. There $`𝒵=[-2,2]`$, so (P) cannot be dropped in Theorem 3.1(b).

## 7. Sources read at the cited places

Apart from F1, all of them say what the text says that they say, and their hypotheses are satisfied where they are used.

- *Used in the proofs:* Simon, arXiv:0711.2700v1 (Theorem 1.16, p. 11; its proof and the remark on p. 40; Theorem A.7, p. 54). Version 1: Section 2, Lemma 8 with its proof, the proof of Theorem 2; Proposition 3, see F1. The paper: Theorem 3, (9.1), (9.2), remark (ii) at the end of Section 6.
- *Models of proofs and credits:* Craig–Simon, Duke Math. J. 50 (1983) (Lemma 4.1, Theorem 4.2, p. 556–557); del Rio–Jitomirskaya–Last–Simon, J. Anal. Math. 69 (1996) (Theorem 5.2, Lemmas 5.3, 5.4, p. 165–167); Last–Simon, Invent. Math. 135 (1999) (Theorems 8.1 to 8.3, p. 360–363); Goldsheid, arXiv:2008.11050v1 (Theorem 4.1, (20) to (28), Lemma 4.3, p. 12–14; Section 4.2, p. 16); Shubin–Vakilian–Wolff, authors' version (Theorems 4.5, 4.6, Corollary 4.7); Lenz–Müller–Veselić, arXiv:math-ph/0607063v1 (Theorem 2, p. 7); Gorodetski–Kleptsyn, arXiv:2403.15970 and Comm. Amer. Math. Soc. 5 (2025) (Theorems 1.4, 1.12); Jitomirskaya–Last, Acta Math. 183 (1999) (Corollary 4.3); Landrigan–Powell, arXiv:2107.10883v1 (Theorem 2.3, p. 11; Theorem 6.2, p. 28).
- The parts of Sections 1 and 7 and of the proposed text for the sheet that describe Sections 3.1 to 3.5 are correct.

## 8. What was not checked

- I read the other sections once, but I did not audit them. I checked only the statements that my part uses: Theorem 2.1(a) as a consequence of Proposition 10, Step 1 of Theorem 2.2, and Lemma 2.3.
- The theorems of version 1 and of the paper were taken as given.
- Taken as known: Frostman's lemma, Vitali's covering lemma, Weyl's inequalities, Jacobi's formula for minors, elementary facts on subharmonic functions, Chebyshev's estimates.
- I made no search for earlier results beyond the works that the text quotes.
