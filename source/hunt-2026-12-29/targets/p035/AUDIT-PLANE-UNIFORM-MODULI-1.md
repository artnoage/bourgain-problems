*Report of an AI agent (Grok Bot using Grok Build), 30 and 31 December 2026, that had no part in writing the text. No human has checked it. The object is Sections 1 to 7 of the audited version of `NOTE-FLOWS-ARBITRARY-SLICES.md`. The findings 1 to 9 are carried out in the published version, with the texts of this report. Section 4 below contains a second derivation of Proposition 4. The other sections of the audited text are the object of `AUDIT-PLANE-UNIFORM-MODULI-2.md` and `AUDIT-PLANE-UNIFORM-MODULI-3.md`. sha256 of the original report: 8eca93e0938a60e0554f67be745499be2ae40d205dde3b11268b8d5b5f70d5be.*

# Audit of `NOTE-FLOWS-ARBITRARY-SLICES.md`, part 1: Sections 1 to 7 (Parts 1 and 2)

This report was written by an AI system. Object: the audited version of `NOTE-FLOWS-ARBITRARY-SLICES.md`, called [V]. The hashes of all four texts of the package agree with the numbers that were given to me ([V] = `72413a97…84e08f5cf6`). Line numbers refer to the audited file, not to the published version.

## 1. Verdict

**Part as a whole (Sections 1 to 7): VALID WITH MINOR FIXES.** I found no error and no gap. The fixes concern the wording only. None of them changes a proof step, a constant or a later use.

| Item | Verdict |
|---|---|
| Section 1: well-posedness, (1.1), (1.2), (1.3) | VALID |
| Lemma 1, (2.1), (2.2) | VALID |
| Lemma 2, (2.3)–(2.5) | VALID |
| 2.1: (2.6), (2.7), (2.7a), (2.8) | VALID |
| Lemma 3, (2.9) | VALID |
| **Proposition 4**, (3.1)–(3.13) | **VALID** |
| Lemma 5 (i)–(iv) | VALID |
| Lemma 6, (3.14), (3.15) | VALID |
| **Theorem 7** (a), (b), (c), (d) | **VALID** |
| Remark 3.6 (not used in the text) | VALID WITH MINOR FIXES (finding 4) |
| Section 4: (4.2), (4.3), cells | VALID |
| Lemma 8, (5.2), (5.3) | VALID WITH MINOR FIXES (findings 1, 2) |
| (5.1), (5.4), (5.5) | VALID |
| Lemma 9 (C1), (C2), (C3) | VALID |
| Lemma 9 (C4) | VALID WITH MINOR FIXES (finding 3) |
| Lemma 10, (7.1) | VALID |

Sections 1 to 7 contain no corollary.

I derived every statement again by hand, line by line, in five separate readings; the last one was made from the beginning, after all other work, and gave the same result. All identities were also checked by computer algebra. Proposition 4 has a second derivation (Section 4). Proposition 4, Theorem 7, Lemma 9 and Lemma 10 were tested numerically with up to 12 separated scales (Section 5; evidence, not proof).

## 2. Findings

All findings are minor. "Serious" would mean that a proof step or a later use changes; this happens nowhere.

**Finding 1. Lemma 8, last sentence (l. 417): "(constants depend on $`K_0`$)".**

The constant $`c_1`$ in "Gauss" is declared to be absolute, and (C4) combines (5.2) for $`𝒦^d`$ with (5.4), where $`c_1`$ must be small compared with the exponent $`c`$. So the exponent must not depend on $`K_0`$. The proof gives this: in Duhamel's formula $`K_0`$ enters only as a factor in front. (In Section 10 $`K_0`$ is absolute anyway.)

*Corrected text:* "(the constant $`C`$ depends on $`K_0`$, the exponent $`c`$ does not)". It would also help to say once that $`c_1`$ is chosen smaller than the finitely many exponents that occur in the applications of (5.4).

**Finding 2. Lemma 8 (l. 410), range of the times.**

"$`x=t'-t\le5`$" alone is not enough, because (5.2) and (5.3) are written with $`l(z,n)`$ and $`\vartheta_n`$. They would be wrong for $`t`$ far from $`n`$.

*Corrected text:* "For $`n\le t<t'\le n+5`$ and $`i,j\in\{0,1\}`$". All uses are in this range (I checked 2.1, (5.5), (C1), (C4) and the chain in Lemma 10).

**Finding 3. (C4) (l. 494): "$`d`$ bounded and measurable".**

In Section 6 $`u,\chi,\bar\chi`$ are smooth. If $`d`$ is only measurable, the equation of (C4) can in general not hold with smooth functions.

*Corrected text:* "Let $`0\le d\le K_0`$ be smooth". This is enough: in Section 10, Step 5, $`d=\kappa\Delta`$, which is smooth for $`n>n_1`$. (The proof also works for measurable $`d`$, if the equation is understood in the weak sense.)

**Finding 4. Remark 3.6, last sentence (l. 363): "So Theorem 7 holds for the limit with the same constants".**

The data $`\psi,d`$ satisfy the hypotheses with respect to the limit geometry, but for the approximating geometries $`D^{(i)}\ne D`$ and $`\varphi_M^{(i)}\ne\varphi_M`$. So one sentence is missing.

*Repair (complete):* on the compact set $`𝕋\times[n_0,\bar n]`$ there are $`\varepsilon_i\to0`$ with $`l^{(i)}\le(1+\varepsilon_i)l`$ and $`\varphi_M\le(1+\varepsilon_i)\varphi_M^{(i)}`$. Apply Theorem 7 for $`\lambda_0^{(i)}`$ to $`\psi^{1/(1+\varepsilon_i)}`$ and $`d/(1+\varepsilon_i)`$, and let $`i\to\infty`$. The constants do not change.

**Finding 5. Section 1 (l. 118), the sentence in parentheses on $`𝖷`$.**

$`\lambda_0dy`$ is an infinite measure on $`ℝ`$, so "$`𝖷_0\sim\lambda_0`$" and "$`𝔼[𝖷_0|𝖷_s=y]`$" are not meant literally.

*Corrected text:* add "(understood as a quotient of densities: $`m_s(y)=\lambda_s(y)^{-1}\int z\,\lambda_0(z)\,𝗉_{0,s}(z,y)\,dz`$ with the transition density $`𝗉`$ of $`𝖷`$)". The sentence is an explanation only; $`m`$ (and $`h_s`$ in 8.1) are defined by the equations.

**Finding 6. Laws on $`𝕋`$ and laws on $`ℝ`$.**

In 3.1 $`𝗐`$ is a law on $`𝕋`$; in (C4) and Lemma 10 it is a law on $`ℝ`$. The bridge (for periodic integrands one may project the law to $`𝕋`$) is stated only in Section 10, Step 2.

*Suggestion:* put this sentence at the beginning of Part 2.

**Finding 7. Theorem 7 (l. 339): $`K_2\ge0`$.**

For $`K_2=0`$ the formula $`\kappa_0=\min\{(17K_2)^{-1},\dots\}`$ has no meaning (the case is trivial, $`d=0`$). *Corrected text:* "$`K_2>0`$".

**Finding 8. Proof of Lemma 3 (l. 204): "$`\Xi_*=\max_{n\le n_1}\Xi(n)>0`$".**

If $`\Xi=0`$ for all $`n\le n_1`$ (this happens only for constant $`\lambda_0`$), there is nothing to prove. Add "(if $`\Xi_*=0`$, there is nothing to prove)".

**Finding 9. Proof of Lemma 10, step (2) (l. 539): "at distance $`\le\frac12`$ from the prescribed point".**

It is not said at which time this distance is measured. If it is measured at the end time of the step, then the next step has length at most $`\frac12+1+\frac12e^{4/3}<4`$, and the last step at most $`\frac12+4`$, so (5.3) with its number $`8`$ applies. *Corrected text:* "at $`\vartheta`$-distance $`\le\frac12`$, at the end time of the step, from the prescribed point".

## 3. Answers to seven groups of questions

**(a) Section 1.** The equation is $`\partial_s\lambda=(\frac12\lambda^{-1/2}\lambda')'`$. The constants $`\min\lambda_0,\max\lambda_0`$ are solutions, so by comparison the coefficient stays in a compact part of $`(0,\infty)`$, and the standard theory gives a unique smooth periodic solution for all $`s`$. $`m-y`$ solves a linear uniformly parabolic equation with smooth periodic coefficients. $`L=s\,\partial_y(𝖼\,\partial_y)`$ is symmetric for $`dy`$. The identities for $`a,k,𝔢,𝔭,V,\gamma`$, the commutator $`\partial_nD=D\partial_n+\frac\gamma2D`$ and (1.3) are correct.

**(b) Lemmas 1, 2, 3.**
- *Lemma 1.* The initial conditions are right: $`k=s𝖼''\to0`$, so $`𝔭\to\frac23`$ uniformly as $`s\to0`$; and $`𝒢=2\lambda\gamma`$ has the initial value $`2\lambda_0>0`$. (2.2) is linear in $`𝔭`$ with a zero order coefficient that is bounded on compact intervals of $`s`$. $`𝒢`$ solves $`\partial_s𝒢=(\frac12𝖼𝒢)''`$, whose coefficients are smooth up to $`s=0`$. (2.1) follows with the stated constants.
- *Lemma 2.* The constants 2 and 17 are really absolute, also with gaps. Only (2.1) enters. The number $`c_0(\lambda_0)`$ is used only to start the continuity argument. First claim: the minimum of $`\frac23K-4\sqrt K|a|+\frac32Ka^2`$ over $`|a|`$ is $`\frac23K-\frac83`$, which is positive exactly for $`K>4`$. Second claim: $`\frac{a^2}2+4𝔭-\frac83\le8\le9`$ (use $`𝔭\le2𝔢`$), $`𝒬(z^2)\le36-\frac12\alpha^2`$, $`𝒬\Phi\le1296-9\alpha^2`$, and $`288-144=144`$, $`\sqrt{288}<17`$.
- *Lemma 3.* The argument $`\Xi_*\le C(1+\Xi_*)^{1/2}`$ is correct. It uses (2.7) only on past cylinders of size $`\rho\le1`$, where $`𝔢\le C𝔢(y_2,n_2)`$ by (2.9) and $`|D\log\,𝔢|\le2\sqrt3`$. The inductions for $`D^ja`$, $`D^j𝔭`$, $`D^j𝔢`$ are correct.
- *2.1.* There is no circle: Lemma 3 uses (2.7) only; Lemma 8 uses Lemma 3; the second proof of (2.8) for $`\alpha`$ uses Lemma 8. (2.8) is used later only in the proof of Lemma 6, for $`\alpha`$. The numbers $`\frac19+4e^{2/3}<8`$ and $`0.107<\frac19`$ are right.

**(c) Proposition 4.** Correct. The points where such an argument could break:
- *Boundary terms.* All functions are periodic in $`y`$, so there are none in $`y`$. In $`n`$: in (3.10) only $`\int\varrho r^2`$ at $`\bar n`$ appears with the wrong sign, and it is $`\le R^2ℋ`$; in Steps 4 and 5 $`\zeta(n_0)=0`$, and the terms at $`\bar n`$ have the good sign.
- *Finiteness.* The term $`\varepsilonℬ`$ is absorbed only after the reduction to $`[n_0+\tau,\bar n]`$, where $`ℬ<\infty`$. The constant does not depend on $`\tau`$.
- *Derivatives of $`d`$.* $`Df`$ contains $`Dd`$, for which no bound is assumed. It is removed by (3.3) in step (iii). Correct.
- *Number of scales.* The length $`\bar n-n_0`$ enters nowhere. Every integral over $`n`$ is controlled by $`\int\!\int\varrho(𝔢+d)`$, or by $`\sup_n\int\varrho`$ times the length 1 of the interval where $`\zeta'\ne0`$, or it is absorbed. The constant depends on $`K_0`$ and $`R=\max(R_0,4K_0)`$ only.
- *Choice of the functional.* The fourth moment is needed, as the text says: for a Gaussian density of variance $`2\tau`$ in arc length $`\int\varrho\hat r^2=\frac1{2\tau}`$, whose integral is a logarithm, but $`\int\varrho\hat r^4=\frac3{4\tau^2}`$ is integrable at infinity, and $`\zeta`$ removes the singularity at $`\tau=0`$.
- *The statement is not trivial.* The pointwise inequality $`\alpha\le C𝔢`$ is false: on a stationary front $`\alpha`$ is a constant multiple of $`𝔢^{2/3}`$ (Section 4, check 3).

**(d) Lemmas 5, 6 and Theorem 7.** Correct. The constants are chosen in this order, without a circle:

| Constant | depends on |
|---|---|
| $`C_V`$, then $`K_0=\max(4,\frac32(1+C_V))`$ | nothing |
| $`R=\max(R_0,2\delta_0C_V)`$ | $`R_0,\delta_0`$; $`R\le C(1+R_0)`$ |
| constant of Proposition 4 | $`K_0,R`$ |
| $`M_0=C(K_0)(1+R^2)\le C(1+R_0^2)`$ | $`R_0`$ only; **not** $`K_2`$, $`\kappa`$, $`\delta_0`$ |
| $`M\ge M_0`$; then $`C_M`$ in $`ℐ\le C_Mℋ`$ | $`R,M`$; **not** $`K_2`$, $`\kappa`$ |
| $`C_{\delta_0}=2+2/\delta_0`$ | $`\delta_0`$ |
| $`\kappa_0=\min\{(17K_2)^{-1},(2K_2C_MC_{\delta_0})^{-1}\}`$ (with $`2K_2`$ for non-smooth $`d`$) | $`K_2,M,R,\delta_0`$ |
| $`C_*`$ | $`R,M,\delta_0`$ |

Because $`M_0`$ does not depend on $`K_2`$, Section 10 may take $`K_2=C_M`$ after $`M`$.
- *Reweighting.* (3.7) with $`F=1`$ gives $`ℋ\le C_{\delta_0}(\int𝗐(\bar n)\psi+\kappa K_2ℐ)`$, and $`ℋ<\infty`$ is justified in the text. In (b) the factor is $`3+2/\delta_0`$.
- *Killing rate that is not smooth.* Mollified rates satisfy $`d_i\le2\kappa K_2\varphi_M`$, because $`\varphi_M`$ is continuous and positive; the laws converge by the Feynman–Kac formula, because $`Y_t`$ has a density for $`t>n_0`$. No derivative of $`d`$ or $`\varphi_M`$ is used.
- *Smallness of $`\kappa`$.* It is necessary, and $`\kappa_0`$ has to go to 0 with $`\delta_0`$ (Section 5, "long fronts"). The order of the constants in the text respects this.
- *Lemma 6.* The chain in (3.14) needs at most $`C(1+\ell_0)`$ steps and ends at $`n+j`$ with $`2\le j\le2\ell_0+8`$ (even $`2\ell_0+5`$); the terms with $`n+j+2>\bar n`$ are bounded by $`\sup_n\int\varrho`$.

**(e) Section 4, Lemmas 8 and 9.** Correct.
- *Coefficients on unit cells:* on $`[n,n+5]`$ $`\log\,\bar l\in[0,\frac{10}3]`$, and all $`\theta`$-derivatives of $`\bar l,a,k`$ are bounded by absolute constants by Lemma 3. So the control is uniform.
- *(4.2), (4.3):* $`F_\epsilon`$ is a subsolution up to $`\frac V2\epsilon`$; the factor is $`\exp(-\frac12\int V)`$, as stated.
- *Exponent $`\frac54`$:* $`\int_0^4x^{\frac12-p}dx<\infty`$ needs exactly $`p<\frac32`$. *Exponent 2:* energy inequality with $`\zeta=\min(1,n+2-t)`$, $`|v|\le2A_1`$.
- *Sum over $`i`$:* it is finite because the sources vanish for large $`n`$, and each term keeps its own factor $`\exp(-\frac12\int_{n+2}^{n+i-1}V)`$; no decay in $`i`$ is claimed or needed here.
- *(C4):* the initial measure depends on $`(y_*,n_*)`$, $`d`$ and the geometry only, not on $`u`$, because $`\tilde{𝗐}^{t'}`$ starts with $`𝗐_0`$ and not with $`\mathrm{sgn}(u)𝗐_0`$; its mass is $`\le2`$.

**(f) Lemma 10.** Correct. $`\kappa\int\!\int𝗐\Delta\le C`$ and $`\frac N2B\le\Delta`$ give $`C/\kappa`$. In (2) the total time lies in $`[i+2,i+5]\subset[i+2,2i+4]`$, so $`i+2`$ steps of length in $`[1,2]`$ exist for every $`i\ge1`$. In (3) the time intervals are disjoint for fixed $`i`$ and contained in $`[n_*+1,\infty)`$. $`C_6`$ is absolute ($`\kappa\Delta\le C`$), so $`R_0^*=1+\log\,C_6`$ is absolute; it is used only for the convergence of $`\sum_ie^{-R_0(i-1)}C_6^i`$.

**(g) Dependence on $`\lambda_0`$.** None. Smoothness and positivity of $`\lambda_0`$ are used only qualitatively: existence of the solution, limits for $`s\to0`$, existence of maxima, finiteness of integrals. No constant of Sections 1 to 7 depends on $`\lambda_0`$; the only exception, $`c_0`$ in the proof of Lemma 2, is named in the text and disappears.

**Sentences stronger than what is proved.** I found none in Sections 1 to 7 apart from finding 4. The plan of the proof says that "the integral of $`\alpha`$ along the path is bounded in the mean". This is true only with the killing rate $`\delta_0V`$, which the same sentence mentions: on a stationary front that lives for a time $`T`$ the mean without killing is about $`T`$. The sentence that the heat flow has no bound for $`m'`$ is true: for two equal point masses at $`\pm x_0`$ one has $`m=x_0\tanh(x_0y/2s)`$, $`m'(0)=x_0^2/2s`$. Nothing in Sections 1 to 7 claims anything about Bourgain's question.

## 4. Second derivation of the most critical step (Proposition 4)

The idea is to use the path in both directions of time. Notation as in 3.1 and 3.2; $`q=D\log\,𝗐=\bar r-\frac a2`$. Put
```math
𝖯F=\partial_nF+LF+2rDF=J^{-1}(\partial_n+L-𝔳)(JF),\qquad
𝖯^*F=-\partial_nF+LF+2qDF=𝗐^{-1}(-\partial_n+L-d)(𝗐F).
```
$`𝖯`$ is the generator of the path weighted by $`J`$, $`𝖯^*`$ the generator of the reversed path.

**Step A (one formula for two directions).** Since $`\varrho(r+q)=D\varrho`$, $`\int\varrho(𝖯+𝖯^*)F=2\int(\varrho LF+D\varrho\,DF)=0`$. Hence
```math
\frac d{dn}\int\varrho F=\int\varrho\,[(𝔳-d)F+𝖯F]=\int\varrho\,[(𝔳-d)F-𝖯^*F].\qquad(\mathrm A)
```
Moreover $`𝖯(F^2)=2F\,𝖯F+2(DF)^2`$, and the same holds for $`𝖯^*`$.

**Step B (three short equations).** (3.4), (3.5) and (2.3) are equivalent to
```math
𝖯r=\tfrac V2r+D𝔳,\qquad-𝖯^*\bar r=\tfrac V2\bar r+\tfrac12D(V-2d),\qquad-𝖯^*\alpha=-(2\bar r+a)D\alpha-2k\alpha .
```
So $`r`$ is, up to terms of the size $`𝔢`$, a martingale of the forward path, and $`\bar r`$ one of the reversed path. For $`\alpha`$ the second order terms cancel in the reversed direction.

**Step C.** Insert this in (A). The first form with $`F=r^2`$ gives (3.8). The second form with $`F=\bar r^2`$ gives (3.9) at once; the cancellation of all terms $`\bar r\,D\bar r`$, which looks accidental in the text, is automatic. The second form with $`F=\alpha`$ and one use of (3.3) gives
```math
\frac d{dn}\int\varrho\alpha=\int\varrho\alpha\,[𝔳-d-2k+Da+\hat r(2\bar r+a)+2D\bar r],\qquad-2k+Da=-\tfrac43+\tfrac{𝔢}2+𝔭,
```
which is (3.13). Steps A to C were also checked by computer algebra (`cas_reversal.py`).

**Step D (closing).** Forward: $`|r|\le R`$ by the maximum principle for $`𝖯r=\dots`$, so (3.8) gives $`\int\!\int\varrho(Dr)^2\le Cℋ`$. Backward: (3.9) with the weight $`\zeta`$ bounds $`\int\zeta\int\varrho(D\bar r)^2`$ by terms with $`\bar r^2`$ times $`\zeta'`$, $`𝔢`$ or $`d`$. The two halves meet in $`\hat r=r+\bar r=D\log(\varrho l)`$, for which $`\int\varrho\hat r^4\le9\int\varrho(D\hat r)^2`$ for *every* positive periodic density. This absorbs the terms with $`\bar r^2`$, because $`\zeta'\hat r^2\le\varepsilon\zeta\hat r^4+\varepsilon^{-1}\zeta'^2/\zeta`$ and $`\zeta'^2/\zeta\le4`$ on an interval of length 1. Then $`\zeta\int\varrho\alpha`$ decays with the rate $`\frac43-\frac23`$ up to integrable errors. The result is Proposition 4 with a constant that depends only on $`K_0,R_0`$.

**Checks on exact solutions.**
1. *Uniform law, every $`\lambda_0`$.* Let $`𝗐(n_0)=dy`$, $`\psi=1`$, $`𝔳=d=0`$. Then $`\varrho=1`$ for all $`n`$, $`\int\alpha\,dy=1`$, and $`\int𝔢\,dy=\frac13+\int\gamma\,dy\ge\frac13`$, because $`\int𝔭\,dy=\frac23`$. So the left side of Proposition 4 is $`T=\bar n-n_0`$ and $`ℋ\ge1+\frac T3`$. Here the inequality holds with the constant 3 in one line.
2. *Exact tail of one pole* ($`a=2/\sqrt3`$, $`k=\frac23`$, $`𝔢=𝔭=0`$), with $`J=e^{R\theta-(R^2+aR/2)\tau}`$, a Dirac measure as initial law and $`\alpha=e^{\mu\theta+\omega\tau}`$ ($`\theta`$ = arc length, $`\tau=n-n_0`$). Everything is explicit: $`\hat r=-x/2\tau`$ with $`x`$ the distance from the centre, $`\int\varrho\hat r^2=\frac1{2\tau}`$, $`\int\varrho\hat r^4=\frac3{4\tau^2}\le9\cdot\frac1{4\tau^2}`$, and both sides of (3.13) are $`\int\varrho\alpha`$ times $`2\mu^2+2R\mu-\frac{2\mu}{\sqrt3}-\frac43`$. (3.8) and (3.9) hold as well.
3. *Stationary front between two far poles.* The equation $`\partial_nl^2=0`$ has an explicit solution. With the arc length $`\theta`$ from the middle of the gap
```math
a=-\tfrac2{\sqrt3}\tanh(\sqrt3\,\theta),\quad𝔢=\tfrac43\cosh^{-2}(\sqrt3\,\theta),\quad𝔭=2𝔢,\quad\gamma=0,\quad\alpha=\alpha_m\cosh^{-4/3}(\sqrt3\,\theta),\quad\alpha_m=\tfrac{B(1/6,1/2)}{B(5/6,1/2)}=3.252 .
```
($`\alpha`$ is normalized such that $`\int\alpha\,dy`$ is the distance of the poles.) (1.2), (2.2), (2.3) hold (computer algebra, `exact_front.py`). So $`\alpha=2.684\,𝔢^{2/3}`$ there. With respect to the invariant measure $`dy`$ the means are $`\langle\alpha\rangle=1`$, $`\langle𝔢\rangle=\frac13`$, $`\langle V\rangle=\frac12`$. A path that stays for a time $`T`$ in such a front gives the left side $`\approx T`$ and $`ℋ\approx1+\frac T3`$. So the term $`\int\!\int\varrho\,𝔢`$ in $`ℋ`$ is really needed, and Proposition 4 is sharp up to its constant, which is at least 3.

**What the proof really uses.** The drift of the weighted path is $`2D\log\,J`$ with a solution $`J`$ of the backward equation. For an arbitrary bounded drift the estimate would be false: on a stationary front a strong bounded drift can hold the path for a long time $`T`$ near a place where $`𝔢=\varepsilon`$ and $`\alpha\approx2.7\,\varepsilon^{2/3}`$. Then the left side is about $`T\varepsilon^{2/3}`$, but $`ℋ`$ is only about $`1+T\varepsilon`$. So the structure of the weights is essential, and Theorem 7 is stated exactly for this class (end point weights with bounded $`D\log\,\psi`$, and killing).

## 5. Numerical tests

These are floating point computations. They are evidence, not proof, and nothing above depends on them. The scripts and logs are in `checks/plane-uniform-moduli-audit-1`.

*Method.* The solver uses $`\Lambda=l^2`$, for which $`\partial_n\Lambda=\Lambda+\frac12\Lambda\Lambda''-\Lambda'^2`$, on nonuniform grids that follow $`l`$. Backward equations give the quotient of the two sides for *all* starting points $`(y,n_0)`$ at once. "Ratio" is the left side divided by $`ℋ`$ (Proposition 4) or by the right side without its constant (all other statements).

| Test | Data | Largest value |
|---|---|---|
| Lemmas 1–3 | hand-made and 60 random hierarchical measures, scales $`10^{-12}`$ to 1 | $`\gamma>0`$; $`\alpha\le3.28`$, falling to 3.25 on finer grids (exact front: 3.252); $`\lvert m-y\rvert/l\le1.75`$; $`𝔭/𝔢\to2.0000`$ (so $`𝔭<2𝔢`$ is sharp); $`\lvert D𝔭\rvert\le7.2\,𝔢`$ (exact front: $`4\sqrt3`$); $`\lvert\partial_n𝔢\rvert\le2.3\,𝔢`$; $`\lvert DV\rvert\le3.6\,V`$ (exact front: $`2\sqrt3`$) |
| Prop. 4, two bumps | widths $`10^{-2}`$ to $`10^{-10}`$, $`R_0=1,4`$ | 2.41 |
| Prop. 4, nested clusters | 1 to 5 scales, $`R_0=3`$ | 2.67 |
| Prop. 4, separated scales | 3, 6, 9, 12 scales with gaps $`10^{-1}`$, $`10^{-2}`$; three laws for the masses | 2.24; 2.37 if the end time is varied as well (3 scales) |
| Prop. 4, huge gaps | 2 to 4 scales, gaps $`10^{-5}`$, $`10^{-8}`$, $`10^{-14}`$ | 2.08 |
| Prop. 4, Cantor type data | binary trees of depth 2 to 6 (up to 64 bumps), ratios 0.05 and 0.1, equal and unequal masses | 2.04 |
| Prop. 4, hostile rates | $`d=K_0𝟏[\alpha<\eta]`$, $`K_0𝟏[\alpha<\eta𝔢]`$, $`K_0\le100`$; $`𝔳=\delta V`$ | 2.17 |
| Prop. 4, slopes of $`\log\,\psi`$ | 11 values of $`R_0`$ in $`[0,2.5]`$, end time inside a long tail | 2.28 |
| Prop. 4, **long fronts** | one front that lives for $`T=19,37,74,111,185`$; 10 values of $`R_0`$ in $`[0,3]`$ | 2.37, 2.60, 2.78, 2.84, 2.89 (exact limit for $`\psi=1`$: 3) |
| Theorem 7(b), nested clusters, separated scales, Cantor type data | as above | 6.1 ($`\delta_0=0.3`$), 14.4 ($`\delta_0=0.1`$) |
| Theorem 7(b), **long fronts** | $`T`$ as above | $`\delta_0=0.3`$: 5.5, 6.1, 6.6, 6.8, 6.9; $`\delta_0=0.1`$: 11.9, 15.7, 18.8, 19.8, 20.3 (limit from the eigenvalue problem on the exact front: 20.2 to 20.5) |
| Theorem 7(a), $`d=\kappa\varphi_8`$, $`\delta_0=0.3`$ | separated scales, Cantor type data | 6.1, 6.4, 7.1, 11.5 for $`\kappa=0.003,\,0.01,\,0.03,\,0.1`$ |
| (3.10), (3.12) | up to 11 scales, $`\bar n-n_0`$ up to 79 | $`\int\!\int\varrho(Dr)^2\le0.38ℋ`$; $`\int\zeta\int\varrho\hat r^4\le1.46ℋ`$; $`\int\zeta\int\varrho(D\bar r)^2\le0.30ℋ`$ |
| (3.13), integrated | same | balance up to 0.2–0.6 % (one case 1.8 %); the error falls about fourfold when the grid is halved |
| (C1)–(C4) | 2 to 6 scales, gaps down to $`10^{-9}`$, 440 random localized sources, distance in time up to 50 | (C1) 0.85 (with $`c_1=0.002`$, see artefact 4), (C2) 0.43, (C3) 0.85, (C4) 0.63 |
| Lemma 10 | 6 and 12 scales; $`Q,Z`$ from random 1-Lipschitz functions with kinks on all scales; $`\kappa=0.01`$ to 1; $`R_0=2,4`$ | $`\kappa\times`$(left side) $`\le3.2`$; the left side itself $`\le5.5`$ |

*What limits the values.* The number of scales has no influence: from 9 to 12 scales, or from depth 3 to depth 6, the largest values change by less than 3 %. For nested clusters over one fixed background the values of Proposition 4 grow slowly with the number of scales (2.52 to 2.67), but only because the innermost front then lives longer: with a background that is adapted to the innermost gap they are 2.52, 2.57, 2.54, 2.54, 2.51 for 1 to 5 scales. The only parameter with a visible influence is the life time $`T`$ of a single front, and there the values converge to the exact limits of Section 4. For (C1), (C2), (C4) the quotients at a distance of more than 5 in time from the source are much smaller ($`\le0.01`$, $`\le0.01`$, $`\le0.21`$), so nothing accumulates over the scales.

*Theorem 7(a) on long fronts: $`\kappa`$ must be small.* Here $`d=\kappa\alpha`$, and $`\alpha`$ stands for $`\varphi_M`$ (on the exact front $`|D\log\,\alpha|<4/\sqrt3`$, so $`\varphi_M=\alpha`$ for $`M\ge4/\sqrt3`$). On the exact front the ratio stays bounded for $`T\to\infty`$ only if the bottom of the spectrum of $`-L+\kappa\alpha`$ (about $`\kappa`$) is smaller than that of $`-L+\delta_0V`$ (about $`\delta_0/2`$ for small $`\delta_0`$). For $`\delta_0=0.1`$ the computed ratios for $`T=19,74,185`$ are 15, 19, 21 ($`\kappa=0.003`$), 17, 22, 25 ($`\kappa=0.01`$), 22, 36, 44 ($`\kappa=0.03`$), but 83, 615, 21505 for $`\kappa=0.1`$. This does not contradict the theorem. It shows that the hypothesis $`\kappa\le\kappa_0(\delta_0,\dots)`$ cannot be dropped.

*Artefacts that I met and removed.*
1. $`\gamma<0`$ (up to $`-10^{-2}`$) appeared on coarse grids and in one series that started too late for its smallest gap; it disappears with a finer grid or an earlier start.
2. One value 1.338 for $`d=100\cdot𝟏[\alpha<1]`$ came from the loss of positivity of the BDF2 scheme for a stiff rate; backward Euler gives 0.742.
3. (3.10) depended on the grid as long as $`\log\,\psi`$ had corners; with smoothed $`\log\,\psi`$ the values are stable.
4. With $`c_1=0.02`$ in "Gauss" three series gave quotients of 1.7 to 3.0 in (C1), at a distance of 3 to 3.5 in time from the source. The reason is that $`l`$ grows by a factor up to $`e^{2x/3}`$ in a time $`x`$, so this $`c_1`$ is not "small compared with $`c`$". With $`c_1=0.002`$ all six series stay below 0.86. This agrees with the text, which asks for a small $`c_1`$.
5. In the tests of Part 2 only places are used where the grid resolves the unit cell.

## 6. Quoted theorems

Read, with version and date; the hypotheses hold where the theorems are used.

- S. Menozzi, A. Pesce, X. Zhang, *Density and gradient estimates for non degenerate Brownian SDEs with unbounded measurable drift*, arXiv:2006.07158v1 (15 June 2020), Theorem 1.2: (i) two-sided bounds, (ii) gradient in the starting point, (iv) gradient in the end point (here the drift must be Hölder continuous and the diffusion coefficient must have a bounded Hölder continuous gradient). In the coordinate $`\theta`$ the coefficients are smooth with absolute bounds, so all conditions hold. The remark of [V] on the centre of the Gaussian functions is right: the drift is bounded and $`x\le5`$.
- N. V. Krylov, *Parabolic and elliptic equations with VMO coefficients*, arXiv:math/0511731v1 (30 November 2005), Theorem 2.1 (non-divergence form, used for (2.7a), with $`q>3=d+2`$ for the embedding) and Theorem 2.4 (divergence form, used for (5.5)). The leading coefficients are Lipschitz in $`x`$, so they are in the class $`\mathrm{VMO}_x`$.
- The parabolic Harnack inequality (Moser; Krylov–Safonov) is standard; for $`\alpha`$ the text gives a second proof, which I checked. Girsanov's theorem and the Calderón–Zygmund theorem for the parabolic metric are used in standard form.

## 7. What was not checked

- Sections 8 to 22 of [V], and [B], [R], [P]. I read Section 10 only to see in which order the constants are chosen and whether Theorem 7, Lemma 9 and Lemma 10 are used under their hypotheses: $`N`$, $`M_1`$, $`R_0=\max(R_0^*,2M_1)`$, $`R`$, $`M`$, $`C_M`$, $`\kappa_0`$, $`\kappa`$, $`K_1`$. There is no circle in this list. This is not an audit of Section 10.
- The proofs of the quoted theorems.
- Other reports. I did not look for the reports of the AI agents that had checked the text before. I saw the short remarks (20.1) and (20.3) on such checks only after my own opinion was complete, and did not use them.
