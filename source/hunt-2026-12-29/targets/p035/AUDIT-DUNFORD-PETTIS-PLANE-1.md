*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-LAW-FOR-RARE-LABELS.md` (main weight on § 0 to § 6). The two rows of F1 are in the table of § 11 now, with the texts of this report. In § 10.5 the published version says that the programs of the earlier tests are not published, and it refers to Section 7 of this report (F2); there the remark F3 is mentioned, too. The simplification F4 is not carried out. The correction Q-2 is withdrawn, as F5 says; [Q] gives the pages 245–253. Section 3 contains a second derivation of Lemma G7(ii) and of Proposition G8(a). The statements of [V] and [BOX] are taken as given; `AUDIT-PLANE-UNIFORM-MODULI-1.md`, `AUDIT-PLANE-UNIFORM-MODULI-2.md` and `AUDIT-PLANE-UNIFORM-MODULI-3.md` are about these two texts. sha256 of the original report: 5a76df474925b6b4512813d62ad20f261c6099c18d1be85943d95e8943611606.*

# Audit, part 1: `NOTE-LAW-FOR-RARE-LABELS.md` (Proposition G and Lemma G1)

(31 December 2026. Object: the audited version of [G] = `NOTE-LAW-FOR-RARE-LABELS.md`, sha256 `ed39939d482f…`, read together with a list of corrections that the authors had made before (items with the letters G and Q, called "known corrections" below); at the end I compared the report with a newer state of this list. Background: the audited versions of [V] = `NOTE-FLOWS-ARBITRARY-SLICES.md`, sha256 `72413a97423e…`, and of [BOX] = `NOTE-LAW-IN-A-BOX.md`, sha256 `afe2c815c115…`. The checksums in the header of [G] agree with these two files.)

## 1. Result

**[G] is correct. I found no gap and no mathematical error.** I derived every statement of § 2 to § 9 twice, line by line, read the whole text twice more against the quoted places, and derived the most critical step also in a second way (Section 3). Everything that has to be corrected is in the list of known corrections (G-1 to G-6). G-5 and G-6 were added to it during my work, and I had not noted these two points myself; I checked them, and both are right and only make the text more precise. My own additions are editorial.

The result is conditional on [V] and [BOX]. I took their statements as given, but I opened every quoted place and compared the statement and its hypotheses with what [G] needs. They fit everywhere. In particular (W2) is proved for every $`t`$, all $`y<y'`$ and every condition, with a constant that does not depend on the probability of the condition.

| Statement | Verdict |
|---|---|
| Proposition G, (W0) to (W3) | VALID |
| Lemma G1 | VALID |
| Lemma G2 | VALID |
| Lemma G3 | VALID |
| Lemma G4 | VALID |
| Lemma G5 | VALID |
| Lemma G6 | VALID |
| Lemma G7 | VALID WITH MINOR FIXES (only the known corrections G-2 and G-6) |
| Proposition G8 | VALID |
| Lemma G9 | VALID WITH MINOR FIXES (only the known correction G-5) |
| Proposition G10 | VALID |
| **Part 1 as a whole** | **VALID WITH MINOR FIXES** (known corrections G-1 to G-6, and the two rows of F1) |

## 2. Findings

None of them concerns the truth of a statement. I also looked for sentences that are stronger than their proofs, for unstated assumptions and for constants used before they are chosen, and found none.

**F1 (editorial; § 11).** Two changes against [V] are stated in the text, but are missing in the table. Add the rows:

| Place | There | Here |
|---|---|---|
| 8.2, (13.2) | $`\Delta\le C\bar\alpha`$, $`ℛ[Q]\le C`$ | $`Z_J,\Delta_J`$ have no upper bound independent of $`q`$ (§ 4, *Attention*); upper bounds are used only for $`Z^\circ,\Delta^\circ`$, (G.14) |
| (16.3) | factor 16 | factor 32 with $`𝒴_J^0`$, and the additional term $`C\int\!\!\int W(\dot\phi_J^2+\dot{\bar\phi}_J^2)`$ |

**F2 (editorial; header, § 10.5, § 10.6).** The reports on tests and on earlier checks, and the older version of [V] that is named in the header, are not in the package that was given to me, so I cannot confirm what is said about them. Nothing depends on it. All numbers of [V] which are quoted in [BOX], Sections 1 to 3, have the right content in the present version of [V]. My own tests (Section 7) show the same behaviour as the tests reported in § 10.5.

**F3 (remark; § 6).** The summand $`\kappa A_1\bar\eta^2`$ in $`\varepsilon_2`$, which gives $`A_1\bar\eta^2`$ in the result, seems to be necessary for a law of this kind. Suppose that, with a small probability, another label has the constant slope 1 at all scales. Then $`\Phi''`$ hardly sees the conditioned label (compare the example in 4(c)), $`\Delta_J`$ is very small, and only $`|u|\le A_1`$ stops the growth. In my computation (with $`A=1`$, see Section 7) $`𝔼^\circ|u|/\bar\eta^2`$ grows with the number of scales up to 9.0 for $`A_1=10`$ and up to 17.2 for $`A_1=20`$. (This is a numerical observation.)

**F4 (optional simplification; § 5, § 6).** For the last step of Proposition G8(a) a one-sided estimate with a two-line proof is enough, see 3(A) and 3(C). The two-sided Lemma G7(ii) is needed only for the gradient estimates.

**F5 (outside my part; page numbers of Bourgain's paper).** The first list of corrections asked in Q-2 for "p. 246" and "246–253". The newer list withdraws this, and my own reading confirms the withdrawal: the quoted sentence is on p. 245, and the paper has the pages 245 to 253. In the scan (matwbn.icm.edu.pl, file `sm77123.pdf`, read on 31 December 2026) the title page contains the quoted sentence and continues, in the middle of a word, on the page with the printed number 246; the last page has the printed number 253. Nothing has to be changed here.

## 3. Second derivation of the most critical step

This is the passage from the clock $`\Delta_J`$ to the deterministic clock $`\Delta^\circ`$: Lemma G7(ii) with Proposition G8(a). $`𝗇`$ is the number of excited $`m\notin𝒮`$.

**(A) One-sided comparison of the clocks.** If $`𝗇=0`$, then $`\rho^1_m`$ and its derivatives vanish at $`g_J^{(m)}`$ for all $`m\notin𝒮`$, hence
```math
Z_J-Z^\circ=𝖻\,\alpha\sum_{m\notin𝒮}(\rho_m^0)''(g_J^{(m)})\,|Dg_J^{(m)}|^2\ge0 .
```
In all cases $`Z_J\ge0`$ by convexity. So $`(Z^\circ-Z_J)_+\le Z^\circ𝟏[𝗇\ge1]`$, and by (G.16) $`𝔼^\circ(Z^\circ-Z_J)_+\le32\bar\eta^2Z^\circ`$. The function $`(\bar Q^\circ-Q^\circ)-(\bar Q_J-Q_J)`$ vanishes at $`n_1`$ and solves $`\partial_nv=𝒜_Nv+(Z^\circ-Z_J)`$. By the maximum principle it is at most the solution $`v_J\ge0`$ with the source $`(Z^\circ-Z_J)_+`$, and $`𝔼^\circ v_J`$ solves the same linear equation with a source $`\le32\bar\eta^2Z^\circ`$. By comparison $`𝔼^\circ v_J\le32\bar\eta^2(\bar Q^\circ-Q^\circ)`$. Therefore
```math
𝔼^\circ(\Delta^\circ-\Delta_J)_+\le32\,\bar\eta^2\Delta^\circ\qquad\text{at every place with }n\ge n_1.\qquad(1)
```
This uses neither Lemma G4(c) nor (G.10) nor a kernel.

**(B) Model without the quasilinear terms.** Let $`-\partial_nu=Lu+x_J-\kappa\Delta_Ju`$ with $`|x_J|\le X_J`$, $`|u|\le A_1`$. By Kato's inequality
```math
-\partial_n|u|\le L|u|+X_J-\kappa\Delta^\circ|u|+\kappa A_1(\Delta^\circ-\Delta_J)_+ .
```
Let $`𝗐^\circ`$ be the law of the path $`Y`$, started at a place $`P_*`$ and killed at the rate $`\kappa\Delta^\circ`$. It does not depend on $`J`$, and $`\kappa\int\!\!\int𝗐^\circ\Delta^\circ\le1`$. With Lemma G7(iii), (1) and $`Z^\circ\le2\Delta^\circ`$
```math
𝔼^\circ|u(P_*)|\le\int\!\!\int𝗐^\circ\bigl(C\bar\eta^2Z^\circ+32\kappa A_1\bar\eta^2\Delta^\circ\bigr)\le C\bar\eta^2\Bigl(\frac1\kappa+A_1\Bigr).
```
The number of scales, $`q`$ and the probability of the condition do not enter. This is the order of the result of Proposition G8(a).

**(C) The true equation.** Multiply (10.4) by $`j'(u)`$, where $`j`$ is a smooth convex approximation of $`|u|`$. With $`\Theta_1=\Theta/(1+\Theta)`$, $`|\Theta_1|\le\frac17`$, the terms with $`j''`$ are together $`-j''(u)(1-2\Theta_1)(Du)^2\le0`$. So $`|u|`$ is a subsolution with the sources $`-2(D-\frac a2)(\mathrm{sgn}(u)\chi)+\mathrm{sgn}(u)\chi_1^\circ`$ and the killing rate $`\kappa\Delta^\circ`$. In the proof of Lemma 9 (C4) one can test with the positive kernels $`\tilde{𝗐}^{t'}`$; then (C4) holds with $`(\mathrm{sgn}(u)\chi_1^\circ)_+`$ in place of $`|\chi_1^\circ|`$. The additional source enters only as $`\frac87\kappa(\Delta^\circ-\Delta_J)_+|u|`$, and (1) is enough for it.

**(D) Steps 2 to 5 as a Neumann series.** (Notation of [V], Section 10; $`𝔼^\circ`$ in place of $`𝔼`$.) Let
```math
ℱ:=𝔼^\circ\langle\chi\rangle_{5/4}+A_1^{-1}𝔼^\circ\langle\chi\rangle_2^2+𝔼^\circ\langle\chi_1^\circ\rangle_1+\kappa\,𝔼^\circ\langle\Delta^\circ u\rangle_1,
```
and let $`𝒳`$ be the same with $`Du`$ in place of $`\chi`$ in the first two terms. Let $`b=\varepsilon_2\langle Z^\circ+\Delta^\circ\rangle_1+\kappaℳ^\circ\langle\Delta^\circ\rangle_1`$.

 * *(D0)* $`ℱ\le C_M\theta_0\varphi_M𝒳+Cb`$. This is (10.6). It needs (G.17), (G.19) and Lemma 9 (C3) for $`\bar\chi=\chi_1^\circ-\kappa\Delta^\circ u`$. As $`\Delta^\circ`$ is deterministic, $`\kappa\,𝔼^\circ\langle c_*\Delta^\circ\rangle_1=\kappa\,𝔼^\circ|c_*|\,\langle\Delta^\circ\rangle_1`$, and $`𝔼^\circ|c_*|\le Cℳ^\circ`$.
 * *(D1)* $`𝒳\le C\,𝒪ℱ`$ by Lemma 9 (C1), (C2), with the positive linear operator $`𝒪f=f+𝒪_1f+\sum_{i=0,1}\mathrm{Gauss}((f+𝒪_1f)(\cdot,n+i))`$, where $`𝒪_1f`$ is the right side of (C1) with $`f(\cdot,n+i)`$ in place of the cell means. $`𝒪`$ does not depend on $`J`$.
 * *(D2)* For $`B\ge0`$ with $`|D\log\,B|\le R_0`$ where $`B\ne0`$, and $`B=0`$ for $`n>n_S`$, let $`\tilde u_B=\sum_{m\ge0}𝔼_{(n,y)}[e^{-\frac14\int_n^{n+m}V}B(Y_{n+m},n+m)]`$. By Theorem 7(b), (c), (d) and Lemma 5: $`𝒪(\varphi_M\tilde u_B)\le C_M\tilde u_B`$ and $`𝒪B\le C\tilde u_B`$.
 * *(D3)* Let $`B_1=𝟏[n\le n_S]`$, $`B_2=𝟏[n\le n_S]\,\mathrm{Win}\,b`$. Suppose $`𝒳\le K\tilde u_{B_1}+K'\tilde u_{B_2}`$. As $`b\le CB_2`$, (D0) to (D2) give the same with $`\vartheta K`$ and $`\vartheta K'+C`$ in place of $`K`$ and $`K'`$, $`\vartheta=C_M\theta_0\le\frac12`$. Start with $`K=\sup𝒳<\infty`$, $`K'=0`$ and iterate: $`𝒳\le2C\tilde u_{B_2}`$. This is (10.8); the number $`\epsilon`$ is not needed.
 * *(D4)* Lemma 9 (C4) with the rate $`\kappa\Delta^\circ`$. The terms $`i\le1`$ give $`C_M\theta_0(\varepsilon_2+\kappaℳ^\circ)+C(\varepsilon_2+\theta_0\kappaℳ^\circ)`$. The terms $`i\ge2`$ give $`\frac{C_M\theta_0}\kappa(\varepsilon_2+\kappaℳ^\circ)+\frac C\kappa(\varepsilon_2+\theta_0\kappaℳ^\circ)`$, by Theorem 7(a), (d) (hypothesis $`\kappa\Delta^\circ\le\kappa C_M\varphi_M`$) and Lemma 10 for $`Q^\circ,Z^\circ,\Delta^\circ`$.

Together $`ℳ^\circ\le C_M(\varepsilon_2/\kappa+\theta_0ℳ^\circ)`$, the inequality of [G]. Every law of a path which occurs belongs to $`V`$ or to $`\kappa\Delta^\circ`$, and none depends on $`J`$.

## 4. Seven groups of questions

**(a) § 0.** The statements are consistent. The scaling is right: (W1) gets the factor $`c_1^2L`$, (W0) and (W2) are invariant.
 * *Few labels.* If $`q+1\le A`$, then $`|\hat p_J|\le A`$, so $`u=0`$, $`U_J=f_J`$, $`W_J=0`$.
 * *Each part alone is easy.* $`U_J=f_*`$ has (W0), (W1) and (W2) without a condition, but not (W2) under $`i_k=i`$. Truncation of the slope $`f_J'`$ at every place gives (W0) and (W2) with every condition, but no control of (W1). The content of the Proposition is that one function $`U_J`$ has all properties for all conditions.
 * $`x_{m,i}=0`$ is harmless; nothing is divided by $`\|x\|`$.
 * *Every $`t`$, all $`y<y'`$.* (G.26) holds for every $`t`$ before the limit. Weak lower semicontinuity gives almost every $`t`$, the continuity of $`W_J`$ gives every $`t`$, and the derivative in $`y`$ gives the oscillation. The constant contains neither $`ℙ(J)`$ nor the probability of the condition.

**(b) § 2.** (G.2) to (G.5) and Lemmas G2, G3 are correct; they use only the distributions of single labels. Independent of $`J`$ are: the box, the strands, $`\lambda`$, $`𝗏`$, $`𝐟`$, $`g,Q,Z,\bar Q`$, $`𝗍_m,𝗍_0,\Phi`$, $`R_*`$, $`s_0`$, $`S`$, the sequence $`\varepsilon_j`$, the set $`𝒲^0`$, and everything with the sign $`{}^\circ`$.

**(c) § 3.** All constants in (G.6), (G.7), Lemma G4 and Lemma G5 are correct. I used my own formula for $`j\ne m`$, with $`f`$ the density of $`\varsigma_j`$,
```math
\partial_j\partial_m\Upsilon=-\int_0^\infty\frac{u^2}{r_j^2r_m^2}\,f\Bigl(\frac u{r_j}\Bigr)f\Bigl(\frac u{r_m}\Bigr)\,ℙ\bigl(\text{exactly }𝗌-1\text{ of the other }\varsigma_ir_i\text{ are}>u\bigr)\,du\le0 ,
```
which gives the first part of Lemma G4(c). $`\Upsilon`$ is homogeneous of degree 1 in all variables, including the $`𝗌`$ variables with the value $`𝗍_0`$; so $`r_j\partial_j^2\Upsilon=-\sum_{m\ne j}r_m\partial_j\partial_m\Upsilon`$, and one integration by parts gives the second part. No estimate contains $`1/𝗍_0`$ or the number of labels. The restriction $`\#𝒮\le𝗌`$ in Lemma G5(iii) is necessary: if $`𝗌=1`$, $`|z_2|>2𝗍_2`$ and $`\rho_1^1(z_1)\ge2\rho_2^1(z_2)`$, then $`\Phi''(z)[e_2,e_2]=0`$.

**(d) § 4.** The existence theorem applies. Lemma 13 is used for each fixed $`J`$ separately, and of the registers it needs only smoothness, $`0\le Q_J\le\bar Q_J\le\alpha`$, (8.5) and $`\Delta_J\ge0`$. $`\Theta_u`$ contains no register. The constant of the $`H^2`$-bound may depend on $`J`$; it occurs in no result. The quadratic form of $`Q`$ is used in [V] at these places, and all of them are replaced:

| In [V] | Replaced by |
|---|---|
| Lemma 11(i), 8.2: $`Z,\Delta\le C\bar\alpha`$ | (G.14), for $`Z^\circ,\Delta^\circ`$ only |
| Lemma 11(ii): bound of $`DQ`$ | Lemma G6(iii) |
| (10.2): $`𝔼X\le\varepsilon_1Z`$ | (G.17), Lemma G7 |
| Section 14: bound of $`\dot Q`$; Lemma 20 | Lemma G9 |

No upper bound of $`Z_J`$ or $`\Delta_J`$ is used anywhere.

**(e) § 5.** (G.14) to (G.16) and Lemma G7 are correct. The factor $`2+𝔼^\circ𝗇_m\le34`$ uses the independence of $`𝗇_m`$ and $`i_m`$. (i) holds at every place for all $`n`$, which is needed because (ii) integrates from $`n_1`$. With G-2 there is no problem with the times for which $`\Gamma`$ is defined; the version without $`\Gamma`$ is complete.

**(f) § 6.** All five steps are valid with $`\Delta^\circ`$ and the additional source; see 3(D). *Where $`\bar\eta^2`$ comes from:*
 * For labels $`m\notin𝒮`$ it comes from $`𝔼^\circ(\sum|a_m|)^2\le\bar\eta^2\,𝔼^\circ\sum\beta_ma_m^2`$ and from $`\sum\eta_m\le\bar\eta^2`$, $`\sum\eta_m/𝗍_m=16\bar\eta^2`$.
 * The function of the label $`k`$ itself is not rare under $`i_k=i`$. But $`\alpha|Dg^{k,i}|^2`$ enters $`X_J`$ and $`Z_J-Z^\circ`$ only on the event that *other* labels are large or excited. Alone it cannot reach the truncation, because $`A=(𝗌+1)C_1+𝗌+2`$. This event has a probability $`\le C\bar\eta^2`$.
 * The result $`C\bar\eta^2\alpha|Dg^{k,i}|^2`$ is at most $`C\bar\eta^2Z^\circ`$, because $`Z^\circ\ge𝖻\,\alpha|Dg^{k,i}|^2`$ by Lemma G5(iii). In the old register this square has only the weight $`\beta_k\pi_k(i)`$, so one would get $`\bar\eta^2/(\beta_k\pi_k(i))`$, which is not bounded. This is exactly the reason for $`\Phi`$.

**(g) § 11.** The list is complete up to F1. Nothing is used which [V] proves only with uniform moduli, a fixed number of labels or exchangeable labels. Such hypotheses occur in [V] in Lemma 15, in 13.4 (*Labels*) and in the part *Labels* of the proof of Proposition 23, and all three are replaced.

## 5. The common points

1. *Order of the choices.* $`𝗌`$; the absolute constants, the functions $`\rho^0,\rho^1,f`$, and $`𝖻`$; $`A`$; the constant in (G.14); $`R_0^*,R_0,R,M,C_M,\kappa_0`$; $`\kappa`$; $`K_1`$; $`A_1`$, $`\varepsilon_2`$. Only then the data: $`q,\eta_m,\pi_m`$, $`𝗍_m,𝗍_0`$, $`\varepsilon,s_0,S`$. There is no circle, and no constant of a result depends on the data.
2. *Conditional or in the mean.* Sure: (W0), (W3), $`|u|\le A_1`$, Lemma G6. Under every condition $`(𝒮,(l_m))`$: Lemma G7, Proposition G8, (G.26), (W2). Only without a condition: Lemma G9, Proposition G10, (W1); [G] says so. There is no hidden union bound: every condition is treated alone, with the same constants, for the same functions $`U_J`$.
3. *Objects that must not depend on $`J`$:* see 4(b). $`s_0`$, $`S`$ and $`\varepsilon_j`$ are chosen for the finitely many $`J`$ at once. The measure $`𝗐`$ in (C4) belongs to $`\kappa\Delta^\circ`$.
4. *Every $`J`$.* The construction is made for every $`J`$, and every $`J`$ has positive probability, so the null sets in 18.3 to 18.5 concern only $`t`$ and $`w`$. "For every $`J`$" is proved.
5. *Measurability.* Only finitely many $`J`$; in $`(t,w)`$ it is that of 18.5. No problem.
6. *Dangerous examples.*
   * One label only: trivial law, $`W_J=0`$.

   * The strands of a label $`i`$ are the bad strands if $`i_k=i`$: (W1) is not claimed under a condition. Only (W2) is, and it holds at every place, near these strands too.

   * $`f_i`$ oscillates at many scales: controlled by the clock $`\Delta^\circ`$, which contains $`𝖻\alpha|Dg^{k,i}|^2`$ at every scale; no sum over scales is lost, see 3(B).

   * Strands of all lengths through one point: in the box every strand lives on the whole of $`I`$, and the slices are arbitrary.

   * $`ℙ(i_k=i)`$ very small: $`𝔼^\circ`$ is a mean over the other labels, whose distributions do not change.

   * $`q`$ very large: only $`\sum\eta_m`$, $`\sum1/\beta_m`$, $`\sum𝗍_m`$ and $`\sum\eta_m/𝗍_m`$ enter.

## 6. § 7 to § 9, as second reader

 * *Lemma G9.* (G.21) is exact. The bracket is $`\le C`$ and $`\le2𝗌𝗍_0+9\sum|g_J^{(m)}|^2`$. (ii) follows by comparison with $`\alpha`$. For (iii) the proof of Lemma 20 works for $`\bar\phi_J`$: the formula in front of (14.3) and (15.1) are general, and $`\dot{\bar\phi}_J=\dot\phi_J`$ at $`n_1`$. G-5 is right: after the integration over $`[n_1,n]`$ the end terms $`\int W𝔯_J^2(n)`$ and $`\int\lambda𝖪_J^2(n)`$ stand on the left side and are $`\ge0`$.
 * *Proposition G10.* $`𝖣_t𝖥=\Theta\,𝖣_tu+𝒴_J`$ with $`𝒴_J=𝒴_J^0+\frac{\kappa𝖻}2u(\dot\phi_J+\dot{\bar\phi}_J)`$ is exact; the factor 32 comes from $`(x+y)^2\le2x^2+2y^2`$. Step 2 of Proposition 23 needs only a function $`ℰ`$ which does not depend on $`J`$.
 * *§ 8.* 18.1 to 18.5 and [BOX], Sections 1 to 3, are applied correctly. $`\Lambda\le4\mu(𝒲)`$, $`\bar A=1+CK_1A`$. (2.5) $`\Rightarrow`$ (2.4) in [BOX] is deterministic up to Fubini's theorem, so it holds for $`𝔼^\circ`$.
 * *§ 9.* The chaining is correct: the grid of level $`k+1`$ has at most $`4^{k+2}`$ points, and $`\sum_k\min(2^{-k},2^k\eta_m)\le C\eta_m^{1/2}`$.
 * *§ 10.* Remarks 1 to 4 and the example for the exponent $`\frac12`$ in remark 5 are correct.
 * *Use in [Q].* [Q] quotes (W0) to (W3) for $`𝗌=1`$, $`f_*=0`$, $`c_1=1`$, $`L=10\ell`$, and Lemma G1, exactly as they are proved. The additional index 0 with $`x_{k,0}=0`$ is allowed.

## 7. Computations (tests, not proofs, except the first item)

 * `cas_g.py`: exact computer algebra. Lemma G6(i), $`ℛ[\frac12(Q_J+\bar Q_J)]=\Delta_J`$, (9.3) and (10.4) with free registers, (G.18), the general formula before (14.3), Proposition 21 for arbitrary $`F`$, (G.21), and the formula for $`𝒴_J`$ are identities.
 * `phi_test.py`, `phi_test_norm.py`: 36000 random points, $`𝗌=1,2,3`$, up to 30 labels. All inequalities of (G.7), Lemma G4 and Lemma G5 hold up to rounding errors. The constants needed are: G4(c) 4.5 and 5.7; G5(iii) eigenvalues in $`[2.0,11.4]`$; G5(iv) 14.7. They do not grow with the number of labels.
 * `g7_test.py`: Lemma G7(i) with exact expectations and a search for bad cases, $`q\le11`$. The largest value found for $`𝔼^\circ|Z_J-Z^\circ|/(\bar\eta^2Z^\circ)`$ is 125.3, and no growth in $`q`$ is visible; $`𝔼^\circ𝗇\le30.9\,\bar\eta^2`$ (the text: 32). This program says nothing about Lemma G7(iii): the truncation was never reached, so $`X_J=0`$ in all cases.
 * `zoom_law.py`, `zoom_runs1-3.py`, `zoom_long.py`: my own solver of the law (G.13), over up to 1920 e-folds of the scale.
   * *Restriction.* With the $`A`$ of [G] the law is trivial for so few labels. I took $`A=1`$, $`K_1=10`$ and $`\kappa`$ between 0.15 and 1. So these runs test the mechanism, not the constants of [G].

   * *Set-up.* One conditioned label (two for $`𝗌=2`$) has the probability $`10^{-14}`$ and is active at all scales. One more label is active in one of several windows of scales, with the same small probability for every window. The table shows $`\sup𝔼^\circ|u|/\bar\eta^2`$.

| Case | Number of windows | Law (G.13) with $`Q_J`$ | Law with the old register $`Q`$ |
|---|---|---|---|
| $`𝗌=1`$, density 1, $`\kappa=1`$, windows of 100 e-folds | 1, 2, 4, 8 | 0.148, 0.178, 0.184, 0.187 | 0.174, 0.331, 0.609, 1.057 |
| $`𝗌=1`$, density 1, $`\kappa=0.3`$, windows of 25 | 6, 12, 24, 48, 64 | 0.054, 0.086, 0.116, 0.137, 0.141 | 0.066, 0.120, 0.201, 0.312, 0.355 |
| $`𝗌=1`$, density $`y^2`$, $`\kappa=0.15`$, windows of 25 | 6, 12, 24, 48, 64 | 0.123, 0.212, 0.330, 0.381, 0.398 | 0.140, 0.266, 0.495, 0.770, 0.896 |
| $`𝗌=1`$, density $`\lvert y\rvert^{-0.6}`$, $`\kappa=0.5`$, windows of 100 | 1, 2, 4, 8, 12 | 0.115, 0.174, 0.231, 0.253, 0.257 | 0.125, 0.237, 0.464, 0.875, 1.247 |
| $`𝗌=2`$, density 1, $`\kappa=1`$, windows of 60 | 4, 8, 16, 32 | 0.042, 0.054, 0.059, 0.059 | 0.067, 0.121, 0.198, 0.283 |
| $`𝗌=2`$, density $`y^2`$, $`\kappa=0.5`$, windows of 60 | 4, 8, 16, 32 | 0.080, 0.108, 0.129, 0.137 | 0.106, 0.185, 0.311, 0.463 |

The new law levels off in all cases, and the old one goes on growing up to the end of each run. The last values of the new law differ by at most 15 % from the geometric series which belongs to the damping length $`1/(\kappa\cdot\text{mean of }\Delta^\circ)`$, 51 to 355 e-folds. Every run in the table is at least 4.5 damping lengths long. Shorter runs do not show the effect; some of my first ones were too short, and I repeated them.

 * Lemma G7 along all runs, with those for F3: $`𝔼^\circ|Z_J-Z^\circ|\le10.8\,\bar\eta^2Z^\circ`$ and $`𝔼^\circ|\Delta_J-\Delta^\circ|\le7.8\,\bar\eta^2\Delta^\circ`$. In `zoom_runs1-3.py` also $`𝔼^\circ[\alpha\langle\xi_J,Dg\rangle^2𝟏[|\hat p_J|>A]]\le2.0\,\bar\eta^2Z^\circ`$.
 * `zoom_two.py`: two conditioned labels. With $`𝗌=2`$ $`Z^\circ\ge2.0\,𝖻\alpha\sum_{𝒮}|Dg^{m,l_m}|^2`$. With $`𝗌=1`$ the minimum of this quotient is 0, as in 4(c).
 * `zoom_f3.py`, `zoom_f3b.py`: the computation for F3, up to 6400 e-folds.

## 8. What was not checked

 * The proofs of [V], Sections 1 to 7, and the parts of [V] and [BOX] given to others. I used their statements.
 * The claims named in F2.
 * [Q], apart from the places where it quotes [G].

The programs and logs are in `checks/dunford-pettis-plane-1`. After a first version of this report F3, F5 and Section 7 were corrected, and G-5 and G-6 were taken into account (Lemma G9: "valid with minor fixes" instead of "valid").
