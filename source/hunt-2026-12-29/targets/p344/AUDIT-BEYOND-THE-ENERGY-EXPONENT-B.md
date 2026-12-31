*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-BEYOND-THE-ENERGY-EXPONENT.md` (one file of 693 lines), Sections 7 and 8 and once more 2.2 and 2.3; line numbers refer to that file. The published version is divided into three files, and the numbers of the sections are the same. "Part A" is Sections 1, 2, 3 and 5 (`AUDIT-BEYOND-THE-ENERGY-EXPONENT-A.md`), "part C" is Sections 4 and 6 and the order of the constants (`AUDIT-BEYOND-THE-ENERGY-EXPONENT-C.md`). "(A 1)", "(B 1)" and so on in finding F3 are findings of the two reports on [N]. All findings (F1 to F8) are carried out in the published version. Where a finding offers two ways, the first one is used for F1 (the restriction of the sum) and the second one for F5 (the explicit example). sha256 of the original report: 4c3ec46cfbfe8360e2f901bc0d559ba8262133c6427b15844b86325f65177dd7.*

# Audit B of `NOTE-BEYOND-THE-ENERGY-EXPONENT.md`: Sections 7 and 8, Propositions 2.2 and 2.3, Lemmas 4.3(a) and 4.5(a) for the rank $`n-1`$

**Object.** `NOTE-BEYOND-THE-ENERGY-EXPONENT.md` in the version that was audited, 108736 bytes, sha256 `fb70f96a95a70913e7ab37876f137ca3f30d1c3a4e736cd5666323499df49e1e`. "l. 551" means line 551 of this file. [N] is `SECOND-PROOF-ALL-DIMENSIONS.md` in the version before its own audits, sha256 `79b8388501a432e5447449f42267b692971a96ed89801d9c9459791aff41ac32`; "the corrected [N]" is the published version of this note. Audit of 31 December 2026 by an AI agent that had no part in writing the text. I did not look at other reports.

## 1. Result

**Part B as a whole: VALID WITH MINOR FIXES.**

I derived every step of my part several times, the last times with [N] open at each quoted place. I found no gap and no circular choice of constants, and no inequality is used outside its range. The corrections concern an index set in Proposition 7.1 (F1), a wrong word in the introduction (F2), the version of [N] that is quoted (F3), and the wording of Sections 1, 4.1 and 8 (F4 to F8). No argument and no result of my part changes.

So, if Sections 3 to 6 (parts A and C) and the quoted statements of [N] are correct, Theorem 4.1 holds for the rank $`n-1`$, and Theorem 2 follows from it by Propositions 2.2 and 2.3.

## 2. Verdicts

| Item | Verdict | Remark |
|---|---|---|
| Proposition 2.2 | VALID | quote the corrected [N] (F3) |
| Proposition 2.3 | VALID | |
| Lemma 4.3(a), rank $`n-1`$ | VALID | |
| Lemma 4.5(a), rank $`n-1`$ | VALID | |
| (7.1) | VALID | |
| Proposition 7.1 | VALID WITH MINOR FIXES | F1 |
| Lemma 7.2 | VALID | needs the definition of a system in the corrected form (F3) |
| Proposition 7.3 | VALID | |
| End of the proof of Theorem 4.1 for the rank $`n-1`$ | VALID | |
| Theorem 4.1 for the rank $`n-1`$, given parts A and C | VALID | |
| Section 8 | VALID WITH MINOR FIXES | F4 to F7 |
| **Part B as a whole** | **VALID WITH MINOR FIXES** | |

## 3. Findings

**F1 (minor). Proposition 7.1, l. 551-552.** The sum runs over $`R\inℛ_\varrho`$, and this symbol has two meanings. In [N, 5.1] $`ℛ_\varrho=\{\varrho2^\nu\ge s\}`$. In Lemma 3.4 of the present text (l. 209) $`ℛ_\varrho=\{\varrho2^\nu:\nu\in𝐙\}`$. The proof needs $`R\ge s`$: for the windows ($`\lambda s\le\delta R`$), for the tree, and for $`s'=\beta_0s/R\le\beta_0`$ in [N, 6.5].
*Correction:* write "$`R\inℛ_\varrho`$, $`R\ge s`$" in the sum, or add: "For $`R<s`$ the set $`\Omega_R`$ is empty if $`A\ge A_0`$, because $`W_R*u_i\le C`$ by [N, (3.1)] and [N, Lemma 3.5(b)]." Both are complete. In the application in Section 7.2 $`\tilde R\ge s`$ holds anyway.

**F2 (wrong word). Section 1, item 4, l. 26.** "If the $`n-1`$ waves have different sizes at a point, the events are charged to the smallest one." It is the largest one. In Section 7.2, case (A), the charged wave has the smallest $`k_j`$, that is, the largest local mean $`\lambda_jf_{j,B}=\alpha^{2-k_j}`$. With the smallest one the argument would fail.
*Correction:* "... are charged to the largest one."

**F3 (minor). Quotation of [N], l. 5 and l. 28.** The version of 30 December, 19:23 UTC, is quoted. Its two audits led to corrections, and some matter here.
- *Labels may depend on the wave* (B 1). In Lemma 7.2 and in Proposition 2.2(b) the new labels are $`𝖯^T(g_\theta-g_\iota)/R^2`$, with a different $`g_\iota`$ for each wave. With the old wording of [N, 2.3], read strictly, the new functions would not be a system.
- *[N, Lemma 4.5] has the constant of [N, (4.8)] as a parameter* (A 1), so its number is $`H_*(\zeta,𝖢)`$. It is still uniform in $`q\in I_n`$, and the proof of Proposition 2.2 does not change.
- *One threshold* $`\mu_0`$ (A 2), and the condition $`\delta\le1/(4\sqrt n)`$ in the proof of [N, Lemma 7.6] (B 2). The second one is needed in Lemma 4.3(c) here (part C).

*Correction:* quote the corrected version, or list these four points in Section 1.

**F4 (wording). l. 16 and l. 667.** "They ask whether it is true for $`2\le p<\frac{2(n+1)}{n-1}`$" and "The question of Bourgain and Demeter". They write (arXiv:1403.5335v3, Section 1): "It is reasonable to hope that in the subcritical regime (3) one may be able to replace $`\delta^{-\epsilon}`$ by a constant $`C_{p,n}`$ independent of $`\delta`$. This is indeed known when $`n=2`$ and $`p\le4`$, but seems to be in general an extremely difficult question."
*Correction:* give this quotation, as the corrected [N] does; in l. 667 write "For $`n\ge4`$ the rest of the subcritical range stays open."

**F5 (minor). Section 8, "Limits of the method", l. 669.** The linear programme and its solution are not given: which inequalities, how many pruned waves, which scales. So the sentence "For $`q\ge1.62`$ there are solutions" cannot be checked. The sentence before it ("each of which uses only that a finite system of linear inequalities ... has no solution at $`q=q_0`$") is a heuristic description, because the proof also uses monotone classes and the order of the scales.
I tested the claim with one explicit profile, the focusing example of [N, Section 8]. For one pruned wave, as in 6.2 to 6.4, the claim is true (Section 7, `section8_lp_remark`).
*Correction:* describe the programme and one solution, or replace the sentence by: "For $`n=4`$ the focusing example of [N, Section 8], $`𝗑_m=3\tau`$, $`𝖼=4\tau`$, $`𝖬_{ml}=\tau`$ at every scale, satisfies all inequalities of Lemma 4.3 with $`q`$ in the place of $`q'`$. No scale of it is closing, for $`q>\frac32`$ the flow of a single wave (Section 5) cannot be started at it, and for $`q\ge1.591`$ neither can the flow of 6.4 with one pruned wave (with the weights $`\frac13`$ of 6.4: for $`q\ge\frac{11}7`$). So these inequalities alone do not lead to the critical exponent."

**F6 (cosmetic). Order of the constants, 4.1 and l. 674-680.**
- $`c_\zeta`$ is not in the list of 4.1. Its conditions are scattered: $`\bar c`$ of Proposition 3.1, the open directions in Lemma 5.2, Lemma 6.5, and $`c_\zeta\le c_{ℒ}^2`$ in Section 7.2. It is chosen after $`ℒ`$, $`L`$ and $`\delta`$, so there is no conflict.
- $`\delta`$ must also be at most the number $`\delta_0`$ of [N, Proposition 5.1] for the finitely many balls $`𝒟_\iota`$ and $`𝒟_\pm`$. This is not said. $`\delta_0`$ depends on $`n,b`$ and these balls only.
- Rank $`n-1`$: "without $`\mu_*,\kappa_2,J,\delta_1`$" is not exact, because $`J`$ enters (4.4) and $`J_0`$ for both ranks. Take $`J=2`$.
- $`\bar C`$ in (7.6): $`\bar C=2(n+3)`$ is enough.

**F7 (credits). l. 688.**
- "The credits of [N, Section 8] apply": the corrected [N] says more about what is due to K. Yang and Z. Wang (systems of rank $`r`$, the numbers $`M_r`$ and the recursion, windows, the tree with five grids and layers, the truncations, the averages along a line), and about the norm $`\|\cdot\|_*`$ and the first proof of [N, Theorem 1] in this collection. Refer to that version.
- "To prune a wave by its height at the stopping scale is an idea of Guth, Maldague and Wang": they prune at every scale ("we have to prune wave packets at all of the scales", arXiv:2009.07953v1, Section 2). Du (arXiv:2612.14426v1, Section 2) also uses a repeated pruning, with reference to them.

*Correction:* "To prune a wave by its height is an idea of Guth, Maldague and Wang (loc. cit., Section 2, there at every scale), used again by Du (loc. cit., Section 2), both for the parabola; the pruning in 6.2 is a variant of it at one scale for one of $`n`$ transversal waves." One could add, as the corrected [N] does, that with the loss $`\exp(C(\log(3+\log\frac1\delta))^C)`$ the inequality is in `NOTE-SMALL-LOSS-WHOLE-RANGE.md` (for $`n=4,5,6`$ in the whole subcritical range, for $`n\ge7`$ in a part of it). I did not check that note.

**F8 (cosmetic). Notation.** $`C_6`$ is a constant in the proof of Proposition 3.3 (l. 197) and another one in Proposition 5.1; $`C_2,C_3`$ are constants in 3.2 and also coefficients $`C_m`$ of waves; $`q_0`$ is defined twice (l. 33, l. 220). In l. 544, "slabs of labels in this direction give no gain" is not exact, because Section 5 uses slabs in directions near $`e_n`$ for one wave. Better: "and there is no lower bound for the spread of the labels in this direction, as Lemma 4.3(c) gives it for the rank $`n`$".

## 4. The check, point by point

The letters (a) to (i) number groups of questions.

### (a) (7.1) and [N, (6.2)]

*$`e_n`$ is not orthogonal to the labels.* It is orthogonal to $`𝐯`$. The labels may spread in the direction $`e_n`$, and this is why 7.1 is needed. The proof uses only $`Be_n=e_n`$, $`e_n\perp𝐯`$ and (S3) (labels $`\perp𝐯`$).

*(7.1).* For $`D=\pm e_n+x`$, $`D'=\pm e_n+x'`$ with $`|x|,|x'|\le\varrho_1=\frac b8`$ we get $`D\cdot BD'\ge1-2\varrho_1-b^{-1}\varrho_1^2=1-\frac b4-\frac b{64}\ge\frac{47}{64}`$, $`|D_n|\ge\frac78`$, $`|D|\le\frac98`$.

*$`b^+`$.* Take [N, 6.5] with $`r=n-1`$. Then $`Z_0=\{0\}`$, $`\Gamma^{-1}`$ is the matrix with the rows $`𝖧_1,\dots,𝖧_n`$, and $`(𝖧_n)_n=2(d_0)_n+O(\kappa)`$. Also $`C_i^{new}=C_n^{new}=1`$ and $`C_k^{new}=C_kR`$. The bounds for $`B_{new}`$ use $`n`$, $`b`$, the upper bound for $`|d_0|`$ and the lower bound for $`|(d_0)_n|`$. By (7.1) these two are absolute. So $`b^+`$ depends on $`n,b`$ only. It does not depend on $`q'`$, $`A`$, $`\delta`$, $`\mu`$ or the tolerances, nor on $`R`$ and $`C_k`$, which may tend to 0 (tested with $`R=10^{-20}`$).

*This excludes a possible circle.* The list $`ℒ`$ of Section 3 depends on $`w`$, hence on $`\varepsilon_w`$, hence on $`c_V`$. So $`b^+`$ and $`c_V`$ must not depend on $`ℒ`$. They do not, because 7.2 rescales every piece to the fixed balls $`𝒟_\pm`$. Only $`A_0`$ depends on $`M`$.

### (b) Lemma 7.2

- *(7.3).* The first two bounds are [N, 6.4, part 2]. The third is the inequality for $`\int_0^1W_{h_k}^2(x+v𝐧)dv`$ in [N, 6.4, part 3], before Hölder's inequality is used there. So the condition $`(r-1)\frac{𝗉}2\le1`$ of [N] is not needed, and no exponent enters.
- *Shift and Chebyshev.* $`|S|=\int|\{v\in[0,1]:x+v𝐧\in S\}|dx`$. The inner measure is 0 unless $`V^\flat_h(x-y),V^\flat_l(x-y)\ge c\,𝗍`$, and it is at most $`\min_kC(W_k^\flat(x)/𝗍)^2`$. Correct.
- *Translation by $`y`$.* A translation multiplies the Fourier transform of each component by a character. It changes neither the spectra nor the norms $`\|\cdot\|_*`$, $`\|\cdot\|_2`$. So (W1) to (W4) and (S1) to (S3) are preserved, also if only two of the $`n`$ functions are translated.
- *Change of variables.* $`x'=𝖯^Tx`$ multiplies all measures and all energies by the same Jacobian. The masses do not increase.
- *(H) for the new waves.* They are waves for the same $`\rho,\Lambda`$, with $`T_{new}=T𝖯`$. (H) is assumed for all waves with these $`\rho,\Lambda`$, so it holds with the same $`K'`$, for $`q'`$ and for the exponents in $`𝒬^+`$.
- *Levels.* If $`c2^{-j}\ge𝗍^{-c_A^+}`$, all $`n`$ functions are $`\ge𝗍^{1-c_A^+}`$ on $`S_j`$, their masses are $`\le1`$, and Theorem 4.1 for the rank $`n`$ applies with $`\alpha=𝗍\ge\alpha_0(n,b^+,K')`$. The remaining $`j`$ cost $`C𝗍^{-2c_A^+-2q'}E_h/m_h`$. This is good enough exactly if $`q'\ge q_0-\frac12c_A^+`$, which is assumed.
- *No circle.* Theorem 4.1 for the rank $`n`$ is proved in Sections 3 to 6. Nothing there uses Section 7.

### (c) Proposition 7.1

With $`q^*=\frac{q'}{q'-1}`$, $`\frac1{q^*}=\frac{q'-1}{q'}`$, and $`\varepsilon_5=\epsilon`$, $`\varepsilon_4=\epsilon^2`$, $`\varepsilon_3=\epsilon^3`$, $`c_V=\epsilon^4`$, I get the following exponents of $`A`$, by hand and by machine.

| Step | Exponent | Bound for small $`\epsilon`$ |
|---|---|---|
| 1, retained pairs | $`-\varepsilon_3\min\{q'-1,\frac{(q'-1)^2}{q'},\frac{q'-1}{q'},\frac1{q'}\}`$ | $`\le-\varepsilon_3/(2n^2)`$ |
| 2, part (1) | $`(3-q')c_V+2\varepsilon_3-(2q'-2)\varepsilon_4`$ | $`\le-\varepsilon_4/n`$ |
| 3, part (2) | $`2c_V-2\varepsilon_5`$ | $`\le-\varepsilon_5`$ |
| 4, exceptional points | $`(3-q')c_V+4\varepsilon_4-(2q'-2)\varepsilon_5`$ | $`\le-\varepsilon_5/n`$ |
| 5, main part | $`2q'-2q_0-c_A^++(n-q')c_V+\varepsilon_3+4\varepsilon_4+\varepsilon_5\big(2(n-2)+4q_0+2c_A^+\big)`$ | $`\le-\frac12c_A^+`$ |

All five agree with the text. For $`\epsilon\le\min(\frac{c_A^+}{100n},\frac1{16n^2})`$ all are $`\le-2c_V`$, which leaves room for $`\log^2A`$ and constants.

- *Step 1.* [N, Lemma 5.4, (5.7), (5.8)] hold with $`q'`$ and (H): the exponent enters there only through (2.3) of [N] and $`1<q<2`$. $`\frac{(q'-1)^2}{q'}\ge\frac1{n(n+1)}`$ for $`q'-1\ge\frac1n`$, and this holds for $`c_V\le\frac2{n(n-2)}`$. The number of layers $`\omega\ge\omega_*`$ is $`\le1+\varepsilon_3\log_2A`$; the layers below $`\omega_*`$ have a convergent geometric sum. (7.4) follows from $`m_h>\alpha_1𝔪(P)`$ and $`Y^{-1}X<E_l<YX`$. (7.5) is the tree lemma for each of the $`\le C\log A`$ colours and layers.
- *Step 2.* Cauchy-Schwarz and [N, Lemma 5.3] are used with the roles of $`h`$ and $`l`$ as stated; both orders in the pair are covered. Hölder's inequality with $`q^*,q'`$ and (7.4) give the two integrals.
- *Step 3.* $`|\Omega_R|\le CA^{-(2-c_V)q'}E`$ by (H).
- *Step 4.* $`|\mathrm{Exc}_R|\le CA^{-2q'+c_V-(2q'-2)\varepsilon_5}E`$. Correct.
- *Step 5.* In the case (3) $`\min(V_h,V_l)>A^{1-\varepsilon_5-\varepsilon_4}\ge𝗍`$. The $`n-2`$ inequalities for $`k\ne i`$ cost $`A^{(n-2)(c_V+2\varepsilon_5)}`$. After summation over the $`h_k`$ the bracket is $`\frac{E_h}{m_h}+\frac{E_l}{m_l}+E`$, because $`\sum m_{h_k}\le C`$ and $`\sum E_{h_k}\le CE`$. By (7.4) $`c_{hl}\frac{E_h}{m_h}\le A^{\varepsilon_3}(E_hE_l)^{1/2}`$ and $`c_{hl}\frac{E_l}{m_l}\le A^{\varepsilon_3/2}(E_hE_l)^{1/2}`$.
- *Sum over $`R`$.* $`\sum_R\sqrt{a_R}\big((Ee_R)^{1/2}+\sqrt{a_R}E\big)\le C\log A\,E`$ by Cauchy-Schwarz and (7.5). $`\log\frac1\rho`$ does not occur.

Section 5 below has a second derivation of step 5.

### (d) Proposition 7.3

- *Parameters.* $`\xi=\frac{c_V}{100n}`$, then $`\varepsilon_w`$, then $`\eta`$. All are chosen after $`c_V`$ and $`c_3`$, which depend on $`n,b`$ only. $`\eta\le\varepsilon_w\le\varepsilon_w(n)`$, as Case 1 of 3.4 requires, and $`1<q_1=(1-\varepsilon_w)q_0<q'`$.
- *Hypotheses (3.7) to (3.9)* hold with $`𝖼^a=0`$, $`x_m^a=C\eta`$, $`x_m^b=y_m=\min(𝗑_m(r),\frac32)`$, $`𝖼^b=𝖼(r)+\eta`$. The first inequality in (3.8) is trivial for $`𝖼^a=0`$. At $`r_{max}`$ the lower bound in (3.9) is (4.5b) with [N, Lemma 3.5(a)].
- *(7.7).* From $`\Phi_B=\prod f_{m,B}^w`$ and $`\lambda_mf_{m,B}=\alpha^{2-k_m}`$ the exponent is $`w\sum(y_m-k_m)-2q'+q'k_j`$. Correct.
- *(A), also for $`k_{min}\in(-1,0)`$.* $`𝗁_j\le(q'-(n-1)w)k_{min}-w(k_{max}-k_{min})`$ with $`q'-(n-1)w=\varepsilon_wq_0-\eta^4\in[\varepsilon_w,\frac32\varepsilon_w]`$. If $`k_{min}\le-1`$, the first term is $`\le-\varepsilon_w`$ and the second is $`\le0`$. If $`k_{min}>-1`$, then $`k_{max}-k_{min}\ge\xi`$, the first term is $`\le3\varepsilon_w`$ (it is negative for $`k_{min}<0`$), and the second is $`\le-\frac\xi n\le-4\varepsilon_w`$. So $`𝗁_j\le-\varepsilon_w`$ in all cases.
- *(B).* $`𝗁_i\le3\varepsilon_w+\frac32\xi`$, because all $`k_m\ge k_i-\xi`$.
- *Costs.* (A): $`-\varepsilon_w`$. (B) with $`h_B\le\alpha^{-c_V/7}`$: $`-\frac{c_V}{7n}+\frac32\xi+3\varepsilon_w`$. (B) with large $`h_B`$: $`-\frac15c_V+\frac32\xi+3\varepsilon_w`$. The last two are $`\le-\varepsilon_w`$, since $`4\varepsilon_w+\frac32\xi\le2\xi=\frac{c_V}{50n}`$. In (A) and in (B) with small $`h_B`$ [N, Proposition 5.1] is used with $`\beta=1`$, for every index $`j`$, uniformly in $`C_j`$. This is what it says.
- *Values of $`k`$ and range of $`A`$.* $`k\in\xi𝐙`$, $`-1-\xi<k\le\frac32+O(\eta)`$, so there are at most $`C/\xi`$ values, and $`\alpha^{1/5}\le A=\alpha^{1-k/2}\le\alpha^2`$. So $`A\ge A_0`$ if $`\alpha_0\ge A_0^5`$.
- *Comparison of $`W_R*u_m`$ with $`\lambda_mf_{m,B}`$.* Upper bound for $`m=i`$: (3.5) and $`h_B\ge\alpha^{-c_V/7}`$ give $`CA^{2+\frac57c_V}`$. Lower bound for all $`m`$: $`𝗄_t\le CW_R`$ and $`h_B\le1`$ give $`cA^{2-10\xi}\ge cA^{2-c_V/10}`$. So $`x\in\Omega_{\tilde R}`$, with room for the constants. (3.5) is used only on $`ℬ_B^*`$, where it is proved.
- *Rescaling.* $`d_\iota^{-1}𝒟_\iota\subset𝒟_\pm`$ with distance at most $`0.05\,b<\frac b8`$ from $`\pm e_n`$. $`(M_\iota)_R=\tilde M_{\tilde R}`$, $`\tilde R=d_\iota R\ge s`$ for $`c_\zeta\le c_{ℒ}^2`$, and $`W_R\approx W_{\tilde R}`$. Correct.
- *Conclusion.* $`(n-2)𝖼(r)\ge\sum y_m-\bar C\varepsilon_w`$ and $`y_j\ge\frac{𝖼(r)}{q'}-O(\eta)`$ give $`q'y_m\le𝖼(r)+(n-1)𝖼(r)\frac{\varepsilon_w}{1-\varepsilon_w}+O(\eta)`$. For $`𝖼(r)\le q_0+\frac1{10}`$ the error is about $`4.80\,\varepsilon_w`$, $`5.73\,\varepsilon_w`$, $`6.75\,\varepsilon_w`$ for $`n=4,5,6`$, that is $`(n-1)(q_0+\frac1{10})\frac{\varepsilon_w}{1-\varepsilon_w}`$. As $`\frac{𝖼(r)}{q'}\le1.11`$, $`y_m<\frac32`$, so $`y_m=𝗑_m(r)`$.

### (e) End of the proof

$`r_*=r_{max}`$ is a chosen scale, it belongs to $`𝒯`$, and $`𝖼(r_{max})=O(\eta)\le4c_3`$. So Proposition 5.1 may be used. Yes, (5.1) is needed only for scales with $`𝖼(r)\le q_0+\frac1{10}`$: it is used only at the coarser scale $`r_a`$ in Lemma 5.2, that is at $`\bar\rho_k`$ $`(k\le P_0)`$ and $`\rho_k`$ $`(k<P_0)`$, and there $`𝖼\le q_0+O(\eta)`$. At the finer scale only Lemma 4.3(a) is used. Proposition 7.3 gives (5.1) with $`C_6=1`$. The direction $`e_n\in V=e_i^\perp`$ is allowed in (5.4), because $`e_n\cdot Be_n=1`$.

### (f) Propositions 2.2 and 2.3

*Proposition 2.2.* For $`r\le n-2`$ and $`q\in I_n`$: $`(r-1)\frac qr\le\frac{n-3}{n-2}q_n^+<1`$, $`\frac{r-1}{r+1}q<1`$, $`\frac p{r+1}\le2`$, $`1<q<2`$. In [N, Section 6] the upper bound for $`q`$ is used at two places only, in 6.2 (energy argument) and in 6.4, part 3. So the list in the proof is complete. *Uniformity:* I checked Section 4 of [N] lemma by lemma. The bounds use $`1-(r-1)w\ge c_n`$, $`w\ge\frac1n`$, $`q-1\ge\frac1{n-2}`$, $`q\le2`$ only. In [N, Proposition 4.7] the exponent may vary along the sequence, because the limit argument uses only (4.8), (4.11), (4.12), the form of the $`f_j`$ and Lemma 4.2(a). So $`b_1,\dots,b_{n-1}`$ depend on $`n`$ only.

*Proposition 2.3.* The three regions cover $`𝐑^n`$ up to a null set and give
```math
M_{n-1}\le A'^{\,p-2}+CA'^{\,p-2q_0-c_A}+A'^{-pc_A/(n-1)}K .
```
Theorem 4.1 gives (2.1) with $`\alpha=2^\nu A'`$. The sum over $`\nu`$ converges because $`p<2q_0+c_A`$. $`A'`$ is free and is chosen after the tolerances, so $`\tau K`$ appears with an arbitrarily small $`\tau`$, and the tolerances do not depend on $`\tau`$. The absorption in 2.4 needs exactly this. There $`K'`$ (Lemma 2.1) does not depend on $`\Lambda`$, so there is no circle between $`\Lambda`$ and $`\alpha_0`$.

### (g) Lemmas 4.3(a) and 4.5(a)

Both use a single wave of mass $`\le1`$, so the rank plays no role.
- *4.3(a).* A maximal $`\frac1r`$-separated subset of $`𝒰'`$, (4.5c), (4.5d) and (H) give $`𝖼+q'(2-𝗑_m)\le2q_0+O(\eta)`$. As $`2q_0-2q'=2\eta^4`$, this is the claim. For $`𝗑_m>9n^2`$ it is trivial.
- *4.5(a).* $`w_s*u_1\le C`$ and (4.5b), (4.5c) give $`𝖼(s)\ge2-O(\eta)`$, and all thresholds are $`\le q_0\le\frac32`$.

### (h) Section 8

Correct as they stand: the scope ("Settled", with the condition on [N]), "The size of $`\varepsilon_n`$" (in the chain that leads to $`c_A`$ only $`b_{n-1}`$ comes from compactness), "The critical exponent", "Dependence on other work" (no result with a loss is used; [N, Theorem 1] only for exponents $`2q'<2q_0`$), "Why no scale is lost", and the order for Theorem 2. To be corrected: F4 (l. 667), F5 (l. 669), F6 (l. 674-680), F7 (l. 688). The arXiv numbers belong to the named papers. Whether the points in l. 692 are new in the literature was not searched.

### (i) Examples

*Focusing.* Exponential sums whose labels form a lattice in $`𝐯^\perp`$, with spacing $`\sigma`$ in the $`n-2`$ directions in the span of $`e_1,\dots,e_{n-1}`$ and $`\sigma^\kappa`$ in the direction $`e_n`$. Let $`𝒰`$ be the focusing set and $`\alpha^2`$ the number of labels. Theorem 4.1 needs $`g:=\log_\alpha(E/|𝒰|)-2q_0>0`$.

| | $`g`$ | $`n=4`$ | $`5`$ | $`6`$ | $`7`$ | $`8`$ |
|---|---|---|---|---|---|---|
| $`\kappa=0`$, constant in the direction $`e_n`$ | $`\frac2{n-2}`$ | $`1`$ | $`\frac23`$ | $`\frac12`$ | $`\frac25`$ | $`\frac13`$ |
| $`\kappa=1`$, all caps focused at one point | $`\frac{2(n-3)}{(n-1)(n-2)}`$ | $`\frac13`$ | $`\frac13`$ | $`\frac3{10}`$ | $`\frac4{15}`$ | $`\frac5{21}`$ |

So these examples agree with Theorem 4.1 for $`n\ge4`$.
- For $`n=3`$ and $`\kappa=1`$, $`g=0`$, so Theorem 4.1 is false for $`n=3`$. The proof must use $`n\ge4`$, and it does: $`2-q_0\ge\frac12`$ is used at the end of Lemma 5.2 and in 6.4 (coefficient $`\frac{2-q_0}{n-1}`$).
- *Constant in the direction $`e_n`$ ($`\kappa=0`$).* Then $`M_R*u_i=0`$ for all pieces near $`\pm e_n`$. The flow is sharp, $`𝖼=q_0𝗑_m`$ at every scale, and the waves are almost extremal at all scales. So Proposition 7.3 cannot exclude this case, and only Section 5 can. This is consistent: the example violates (4.5a), because $`E/|𝒰|`$ is too large. There is also an independent confirmation: for waves that do not depend on $`x_n`$ (per unit length in $`x_n`$), Theorem 4.1 follows from [N, Theorem 1] in $`𝐑^{n-1}`$, because its range $`2q<\frac{2(n-2)}{n-3}`$ contains $`2q_0`$ in its interior.
- *$`\kappa>0`$.* $`𝖼<q_0𝗑_m`$, so there must be many events in the direction $`e_n`$. For $`R=1`$ the left side in Proposition 7.1 is $`\le A^{-1/3}E`$ ($`n=4`$, $`\kappa=1`$) and $`\le A^{-0.6}E`$ ($`\kappa=\frac12`$).

*Labels in a slab around the span of $`e_1,\dots,e_{n-1}`$.* If $`|g_n|\le r`$ for all labels, then $`M_R*u_m=0`$ for $`R\ge Cr`$, since $`D\cdot(g-g')=D\cdot B(z-z')\ge cR`$. No event in the direction $`e_n`$ occurs before the scale $`r`$.

*Products in the direction $`e_n`$.* If the label set of a wave is a product of a set in the span of $`e_1,\dots,e_{n-1}`$ and a set in $`𝐑e_n`$, then for exponential sums $`F=F'(x_1,\dots,x_{n-1})\,P(x_n,𝐯\cdot x)`$, $`P(y,t)=\sum_gb_ge(yg-tg^2)`$, with the same variable $`t=𝐯\cdot x`$ for all waves. The table contains the case in which both factors focus. The other danger is a sum over many scales. I took lacunary $`P`$ with $`J`$ scales and the sum over all $`R`$ of the events, restricted to $`\{1/K\le W_R*|P|^2\le K\}`$. It stays bounded, also on the worst slice $`t=0`$: for $`K=4`$ it is there about $`2.16`$, $`2.43`$, $`2.52`$, $`2.52`$ for $`J=10,20,50,200`$ (averages over random points). Without the restriction to $`\Omega_R`$ the sum grows exponentially in $`J`$ on this slice; for generic $`t`$ it stays bounded even without the restriction. So $`\log\frac1\rho`$ does not occur in this example.

*Large heights.* Let $`\varepsilon'>0`$ be fixed. For $`\alpha\ge\rho^{-\varepsilon'}`$ and $`A\ge\rho^{-\varepsilon'}`$ Theorem 4.1 and Proposition 7.1 also follow from the theorem of Bourgain and Demeter with the loss $`\rho^{-\varepsilon}`$ at $`p_c=\frac{2(n+1)}{n-1}`$, with any gain below $`p_c-2q_0=\frac{2(n-3)}{(n-1)(n-2)}`$. So a counterexample would need $`\alpha=\rho^{-o(1)}`$. The new content of the two statements is in this range.

## 5. Second derivation of the critical step (Lemma 7.2 and step 5 of 7.1)

It avoids the dyadic sum in $`j`$ and the Cauchy-Schwarz inequality with the weights $`c_{hl}`$. The constants $`C`$ are those of 7.1; $`𝗍=A^{1-2\varepsilon_5}`$.

*(α) Lemma 7.2.* Let $`𝖻(x)=\min_kW_k^\flat(x)`$ and $`𝖡=\frac{E_h}{m_h}+\frac{E_l}{m_l}+\sum_k\frac{E_{h_k}}{m_{h_k}}`$. We have $`|S|=\int|\{v\in[0,1]:x+v𝐧\in S\}|dx`$, and the integrand vanishes unless $`V_h^\flat(x-y),V_l^\flat(x-y)\ge c\,𝗍`$.
- Where $`𝖻\ge𝗍^{1-c_A^+}`$, all $`n`$ functions are $`\ge𝗍^{1-c_A^+}`$. The integrand is $`\le1`$, and Theorem 4.1 for the rank $`n`$ gives $`\le C𝗍^{-2q_0-c_A^+}𝖡`$.
- Where $`𝖻<𝗍^{1-c_A^+}`$, the integrand is $`\le C(𝖻/𝗍)^2\le C𝗍^{-2c_A^+}`$. By (H) $`|\{V_h^\flat\ge c\,𝗍\}|\le C𝗍^{-2q'}\frac{E_h}{m_h}`$. Together $`\le C𝗍^{-2q'-2c_A^+}\frac{E_h}{m_h}\le C𝗍^{-2q_0-c_A^+}\frac{E_h}{m_h}`$, as $`2(q_0-q')\le c_A^+`$.

*(β) One pair.* For $`\pi=(h,l)\in𝒫_R'`$ and $`y\in𝐑^n`$ let $`S_\pi(y)`$ be the set of the $`x\in\Omega_R\setminus\mathrm{Exc}_R`$ with $`V_h(x-y),V_l(x-y)\ge𝗍`$. There $`1\le CA^{c_V+2\varepsilon_5}\sum_{h_k}m_{h_k}1_{\{W_{h_k}(x)\ge𝗍\}}`$ for each $`k\ne i`$. Multiply these $`n-2`$ inequalities and use (α):
```math
|S_\pi(y)|\le CA^{(n-2)(c_V+2\varepsilon_5)}\,𝗍^{-2q_0-c_A^+}\Big(\frac{E_h}{m_h}+\frac{E_l}{m_l}+E\Big).
```

*(γ) Sum over the pairs, by Minkowski's inequality in $`L^2(\Omega_R\setminus\mathrm{Exc}_R)`$.* As $`V_hV_l\le A^{2+2\varepsilon_4}`$ in the case (3) and $`\|L_P\|_1\le C`$,
```math
\|T_R^{(3)}\|_2\le CA^{2+2\varepsilon_4}\sum_\pi c_{hl}\sup_y|S_\pi(y)|^{1/2}.
```
Here $`c_{hl}^2\frac{E_h}{m_h}=m_lE_h`$ and $`c_{hl}^2\frac{E_l}{m_l}=m_hE_l`$. By (7.4) $`m_lE_h\le A^{2\varepsilon_3}m_hE_l`$ and $`m_hE_l\le A^{\varepsilon_3}m_lE_h`$, so both are $`\le A^{\varepsilon_3}(m_hE_hm_lE_l)^{1/2}`$. Hölder's inequality with four exponents 4 and $`\sum m_h\le C`$, $`\sum E_h\le CE`$ give
```math
\sum_\pi(m_hE_hm_lE_l)^{1/4}\le CE^{1/4}(a_Re_R)^{1/4},\qquad\sum_\pi c_{hl}E^{1/2}\le C(a_RE)^{1/2}.
```
Therefore
```math
\int_{\Omega_R\setminus\mathrm{Exc}_R}|T_R^{(3)}|^2dx\le CA^{4+4\varepsilon_4+(n-2)(c_V+2\varepsilon_5)}\,𝗍^{-2q_0-c_A^+}\Big[A^{\varepsilon_3}(Ea_Re_R)^{1/2}+a_RE\Big].
```

*(δ) Sum over $`R`$.* $`\Sigma_R^{q'-2}\le A^{(q'-2)(2-c_V)}`$ on $`\Omega_R`$, and $`\sum_R(Ea_Re_R)^{1/2}+\sum_Ra_RE\le C\log A\,E`$ by Cauchy-Schwarz and (7.5). The total exponent is
```math
2q'-2q_0-c_A^++(n-q')c_V+\varepsilon_3+4\varepsilon_4+\varepsilon_5\big(2(n-2)+4q_0+2c_A^+\big),
```
the same as in step 5. $`\square`$

For the construction behind (7.3), the raising of the rank in [N, 6.5], there is a second derivation without the matrices $`𝒰,\Gamma`$ in Section 6 of my report on [N], `AUDIT-SECOND-PROOF-B.md`. It covers $`r=n-1`$. There $`𝒦=\{0\}`$, and the lower bound for $`B_{new}`$ on $`(𝐯^{new})^\perp`$ is $`b/C`$ with $`C=4|Bd_0|^2+\sum_k|C_k(a_k-a_i)|^2+b^{-1}`$.

## 6. Proofs of [N] that are used with changed hypotheses

| Place | Taken from [N] | Change | Why it still works |
|---|---|---|---|
| 2.2 | Section 6 for $`r\le n-2`$ | $`q\in I_n`$ | (f) above |
| 2.2 | Section 4, Proposition 4.7 | uniform in $`q\in I_n`$ | (f) above |
| 7.1, step 1 | 5.3 to 5.6, 6.2 | $`q'`$, (H) in the place of $`q`$, (2.3); $`\Sigma_R=W_R*u_i`$ | only $`\Sigma_R\ge W_R*u_i`$ and $`1<q'<2`$ are used |
| 7.1, (7.4), (7.5) | (6.4), (6.5) | $`\omega_*,\alpha_1,Y`$ are powers of $`A`$ | the constants are $`A^{\varepsilon_3}`$, $`A^{2\varepsilon_3}`$; there are $`\le C\log A`$ layers |
| 7.1, step 4 | 6.3, exceptional set | $`A^2`$ in the place of $`S`$ | on $`\Omega_R`$ all $`W_R*u_k\ge A^{2-c_V}`$ |
| 7.2, (7.3) | 6.4, parts 2 and 3 | (7.1) in the place of (6.2) | (7.1) is stronger |
| 7.2 | 6.5 with $`r=n-1`$ | level sets in the place of $`M_{r+1}`$ | measures and energies have the same Jacobian; (a), (b) above |
| 7.3, (A) and (B) | Proposition 5.1, $`\beta=1`$ | $`q'`$, (H) | as in step 1; [N, (5.1)] holds by (3.12) and (7.1) |

## 7. Computations

They are in `checks-beyond-energy-exponent/audit-b` (`.py` with the output in `.txt`). They are tests, not parts of a proof.

| Script | What | Result |
|---|---|---|
| `exponents_prop71` | exponents of the five steps of 7.1, symbolic; numerical bounds for $`n=4,5,6,7,10,20`$, $`c_A^+=10^{-1},10^{-3},10^{-6}`$ | equal to the text; all parts $`\le A^{-2c_V}`$ |
| `classification_prop73` | (A), (B), the three costs, $`x\in\Omega_R`$, the conclusion; exact rational arithmetic, $`n=4,5,6,7,12`$ | all inequalities true; loss in the conclusion about $`4.80\,\varepsilon_w`$, $`5.73\,\varepsilon_w`$, $`6.75\,\varepsilon_w`$ for $`n=4,5,6`$ |
| `bplus_rank_n_minus_1` | [N, 6.5] for $`r=n-1`$, random systems, 120 digits, $`R`$ from $`10^{-2.5}`$ to $`10^{-20}`$, $`C_k\ge10^{-15}`$ | (S2), (S3), [N, (6.15)] true to $`10^{-100}`$; the bounds of $`B_{new}`$ do not depend on $`R`$ |
| `examples_exponents` | focusing examples, $`n=4,\dots,8`$ | table in (i) |
| `product_waves` | products in the direction $`e_n`$: exact check of the product formula; lacunary sums at random points, up to 200 scales for $`t=0`$ and up to 10 scales for other $`t`$ | formula true; the restricted sum over the scales is bounded |
| `interface_checks` | cancellation in Lemma 3.2, coefficients in 6.4, (3.10) in Lemma 5.2 | true |
| `section8_lp_remark` | focusing profile $`𝗑_m=(n-1)\tau`$, $`𝖼=n\tau`$, $`𝖬_{ml}=\tau`$ at the exponent $`q`$; flow of 6.4 with $`k`$ pruned waves; exact linear programming duality | the flow excludes the profile iff $`q<q_k`$; for $`n=4`$: $`q_0=1.5`$, $`q_1=1.5903`$, $`q_2=1.6334`$, $`q_3=\frac53`$; no closing scale; no flow of a single wave for $`q>q_0`$ |

(In the last row $`q_k`$ is the best value over the exponents of the product; with the weights $`\frac13`$ of 6.4 one gets $`q_1=\frac{11}7`$. For $`k=n-1`$ it is the critical exponent.)

## 8. Scope

- *Interface.* The statements of Sections 3 and 5 are used in Section 7 exactly as they are stated. I checked each hypothesis: (d), (e).
- *Outside my part.* I also read Section 2.1, 2.4, Sections 3 to 6 and the quoted parts of [N, Sections 2 to 6] several times and derived the steps again. I found no gap. The only remark is the condition $`\delta\le1/(4\sqrt n)`$ in Lemma 4.3(c) (F3). This is not part of the verdict.
- *Papers.* I read Section 1 of arXiv:1403.5335v3, parts of Sections 1 and 2 of arXiv:2009.07953v1 and of arXiv:2612.14426v1, and only the abstract pages of math/0509262v1, math/0505065v5, 2612.31158v1 and 2612.26385v1 (the last one is quoted in [N, Section 8]). I did not open *Hexagon* 2612.09439v2.
- *Not checked.* The author's own linear programme (F5), `NOTE-SMALL-LOSS-WHOLE-RANGE.md`, and priority in the literature.
