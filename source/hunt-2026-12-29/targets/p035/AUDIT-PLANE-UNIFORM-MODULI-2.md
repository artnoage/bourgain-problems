*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is Sections 0, 8 to 12 and 20 to 22 of the audited version of `NOTE-FLOWS-ARBITRARY-SLICES.md`. The findings are carried out in the published version: F1 and F3 with the text of this report, F2 with a reference to Section 5 of this report; the passages named in F4 (Section 22) and in F5 (the comparison with [D]) are deleted, and the paper of García-Lirola and Grelier (Section 8 below) is cited. Section 3.3 below contains a second derivation of Steps 3 to 5 of the proof of Proposition 14, Section 5 below a proof of what (H) means. Sections 1 to 7 of the audited text are taken as given; `AUDIT-PLANE-UNIFORM-MODULI-1.md` is about them. sha256 of the original report: 1b39d6e9dc53d14c9841a348c93388748dc331e9390c271bc8daa2599d883935.*

# Audit of `NOTE-FLOWS-ARBITRARY-SLICES.md`, part 2: Sections 0, 8 to 12 and 20 to 22

31 December 2026. This report was written by an AI system.

**Object.** The audited version of `NOTE-FLOWS-ARBITRARY-SLICES.md`, sha256 `72413a97423ea090d35ed50c4fe591c9ec5cdffbe7b2994a4ed10224e08f5cf6`. The hashes of all four files of the package agree with the numbers that were given to me. "l. 65" means line 65 of the audited file, not of the published version. As agreed, I took the statements of Sections 1 to 7 as given and only checked that they are quoted correctly. So every verdict below is conditional on Sections 1 to 7.

## 1. Result

I found no mathematical error and no gap. Theorem V follows from the statements of Sections 1 to 7. The constants of Proposition 14 are chosen in an order without a circle. One lemma (Lemma 13) states slightly less than is used later; its proof gives what is needed. The other four findings are small points of presentation. I read the whole part line by line three times, the last time after this report was written, and the verdicts did not change.

| Item | Verdict | Remark |
|---|---|---|
| Section 0 (set-up, statement of Theorem V, remarks) | VALID WITH MINOR FIXES | F2, F5 |
| Lemma 11 (registers) | VALID | |
| Lemma 12 (energy) | VALID | |
| Lemma 13 (existence, sure bound) | VALID WITH MINOR FIXES | F1 |
| Proposition 14 (rarity) | VALID | F3 concerns a superfluous number |
| Lemma 15 (labels) | VALID | |
| Proposition 16 (slope in the direction t) | VALID | uses the addition F1 |
| Theorem V, including "in particular" | VALID | |
| Sections 20 to 22 | VALID WITH MINOR FIXES | F4 |
| **The part as a whole** | **VALID WITH MINOR FIXES** | |

Theorem M and the Corollary are stated in Section 0 but proved in Part 5. I have no objection to the statements. I did not audit their proofs and give no verdict on them.

**General questions.**

* No constant is used before it is chosen, and none depends on something it must not depend on (Section 3.1).
* No sentence is stronger than what is proved. Lemma 13 is weaker than what is proved and used (F1).
* There are no unstated genericity or smallness assumptions. The smallness conditions on $`\kappa`$ and $`\theta_0`$ are stated and absolute.
* The quoted theorems are quoted with their hypotheses, and these hold where the theorems are used in this part.
* I could not break any statement with simple examples or numerically (Sections 6 and 7).

## 2. Findings

**F1. Lemma 13, l. 626–629; used in Proposition 16, l. 762–774. Minor.**

The lemma only says that $`(U,u)`$ is $`C^1`$ in $`t`$. Proposition 16 differentiates the law (9.2) in $`t`$. For this, $`\partial_t`$ must exist also for the derivatives of $`U,u`$ in $`s`$ and $`y`$, and must commute with them. The proof of Lemma 13 gives this (difference quotients, l. 632). Part 5 says it explicitly for moving strands (l. 862), but it is needed already in Section 11. Corrected text:

> $`U`$ and $`u`$ are smooth in $`(s,y)`$. They and all their derivatives in $`(s,y)`$ are of class $`C^1`$ in $`t`$, 1-periodic in $`t`$ (by uniqueness, since $`S`$ does not depend on $`t`$) and continuous in $`(t,\xi)`$, and these derivatives commute with $`\partial_t`$. All derivatives of $`u`$ are bounded uniformly for $`|\xi|\le R_*`$ and $`t\in𝕋`$, and …

**F2. Section 0, l. 65. Minor.**

"It means that $`ℱ(𝕄)`$ is a GT space of cotype 2, see [H, (5.4)]" is correct in both directions. But the proof is only in [H], which is not part of the package. The proof is short; it is given in Section 5 below and could go into a footnote.

**F3. Step 2 of Section 10, l. 669. Cosmetic.**

For $`M_1`$ the text uses "$`R=4K_0`$ in (3.6)". This is not wrong, only unnecessary: for $`𝔳=0`$, $`J=1`$ we have $`D\log\,J=0`$, so Lemma 6 applies with $`R=0`$. Suggested text: "(that is $`\psi=1`$ and $`R_0=0`$ in 3.1; then $`D\log\,J=0`$, and Lemma 6 applies with $`R=0`$; an absolute constant, since $`K_0`$ is absolute)". Nothing else changes.

**F4. Section 22, l. 1105–1111, and (20.1), (20.3). Editorial.**

The statements about earlier referees, their verdicts and numbers, and the hashes of earlier versions cannot be verified from the package. They should be marked as information from the authors. No proof uses them. My own numbers agree with (20.1) and (20.3), see Section 7.

**F5. Section 0, l. 67. Editorial.**

[D], a text on doubling measures, is neither in the package nor in the public repository (state of `main` at the commit `0c68e87b930b3b26a3ec41e0c0be5ce98fec6267`, 31 December 2026, 00:31 UTC). So I could not check the comparison with [D]. [S] and [H] are there, in `source/hunt-2026-12-29/targets/p035/` (`NOTE-LIPSCHITZ-INTERVAL-CANTOR.md`, `NOTE-COTYPE-STRIPS.md`). The text describes them as they describe themselves; I did not audit them. Please add a location or a hash for all three.

## 3. Proposition 14: constants, finiteness, second derivation

### 3.1 Order of the constants: there is no circle

1. $`N=24`$.
2. $`M_1`$, absolute.
3. $`R_0=\max(R_0^*,2M_1)`$ and $`R=\max(R_0,C_V)`$.
4. $`M=C(1+R_0^2)`$.
5. All constants $`C_M`$. Among them is the number $`K_2`$ with $`\Delta\le K_2\varphi_M`$.
6. $`\kappa_0`$ and $`C_*`$ of Theorem 7, for $`\delta_0=\frac14`$ and these $`R_0,M,K_2`$.
7. $`\kappa`$, then $`K_1`$, then $`\theta_0=C_0(\kappa+1/K_1)`$.

No number depends on a later one:

* Theorem 7 (l. 339) gives $`\kappa_0,C_*`$ as functions of $`\delta_0,R_0,K_2,M`$ only.
* $`R_0^*`$ in Lemma 10 (l. 523) is absolute, and the bound $`C(R_0)/\kappa`$ there shows its dependence on $`\kappa`$.
* The constant in (C4) depends on a bound for the killing rate. This rate is $`\kappa\Delta\le C`$, because $`\kappa\le1`$.
* So $`C_M`$ in $`ℳ\le C_M(\varepsilon_1/\kappa+\theta_0ℳ)`$ contains neither $`\kappa`$ nor $`K_1`$. One chooses first $`\kappa`$, then $`K_1`$, with $`C_M\theta_0\le\frac12`$.

### 3.2 Finiteness before absorption, and the cut-off in $`\xi`$

* For $`|\xi|\le R_*`$ all derivatives of $`u`$ are bounded (Lemma 13), so $`𝒳`$ is bounded. For $`n\le n_S`$ we have $`\tilde u\ge\epsilon`$. So $`\rho<\infty`$ before it is absorbed.
* $`ℳ\le2A_1<\infty`$, because $`|u|\le A_1`$ and a cell has measure 2.
* $`\epsilon\to0`$ is taken with $`S`$ fixed. $`S`$ enters only through the factor $`(n_S-n_0+1)\epsilon`$.
* $`𝔼`$ means $`𝔼[\,\cdot\,𝟏_{|\xi|\le R_*}]`$. All quantities under $`𝔼`$ are nonnegative. The weights $`𝗐`$, $`\Delta`$, $`\tilde u`$ and the kernels do not depend on $`\xi`$. So only Fubini's theorem and $`𝔼1\le1`$ are used, and no constant depends on $`R_*`$.

### 3.3 Second derivation of Steps 3 to 5

The text absorbs the quotient $`\rho=\sup𝒳/\tilde u`$. The following version uses a Neumann series instead. It needs no $`\epsilon`$, and it uses $`\|𝒳\|_\infty<\infty`$ and $`S<\infty`$ only qualitatively.

*Notation.* Let $`B\ge0`$ be a function of the places $`n\ge n_0`$ with $`B(\cdot,n)=0`$ for $`n>n_S`$ and $`|D\log\,B|\le R_0`$ where $`B\ne0`$. Put
```math
\tilde u_B(y,n)=\sum_{m\ge0}𝔼_{(n,y)}\bigl[e^{-\frac14\int_n^{n+m}V}B(Y_{n+m},n+m)\bigr].
```
Let $`𝒪_1`$ be the positive linear operator on the right side of (C1),
```math
𝒪_1f(y,n)=\sum_{i=0}^3\mathrm{Gauss}(f(\cdot,n+i))(y,n)+\sum_{i\ge4}\mathrm{Gauss}\Bigl(z\mapsto𝔼_{(n+2,z)}\bigl[e^{-\frac12\int_{n+2}^{n+i-1}V}\,\mathrm{Gauss}(f(\cdot,n+i))(Y_{n+i-1},n+i-1)\bigr]\Bigr)(y,n),
```
and $`𝒪f=f+𝒪_1f+\sum_{i=0,1}\mathrm{Gauss}((f+𝒪_1f)(\cdot,n+i))`$.

*(1) $`𝒳\le C_M\theta_0\,𝒪(\varphi_M𝒳)+C\,𝒪b`$.* Let $`𝒮`$ be the left side of (10.6), so $`𝒮\le C_M\theta_0\varphi_M𝒳+Cb`$. By (C1), $`𝔼\langle Du\rangle_{5/4}\le C𝒪_1𝒮`$. By (C2), $`A_1^{-1}𝔼\langle Du\rangle_2^2\le C\sum_{i=0,1}\mathrm{Gauss}((𝒪_1𝒮+𝒮)(\cdot,n+i))`$. The last two terms of $`𝒳`$ are at most $`𝒮`$.

*(2) $`𝒪(\varphi_M\tilde u_B)\le C_M\tilde u_B`$ and $`𝒪B\le C\tilde u_B`$.*

* Gauss averages: $`\tilde u_B`$ is log-Lipschitz with constant $`R`$ (Theorem 7(c)), $`\tilde u_B(\cdot,n+i)\le C\tilde u_B(\cdot,n)`$ for $`0\le i\le4`$ (Lemma 5(iii)), and a Gaussian function beats exponentials.
* The sum over $`i\ge4`$: by the Markov property and
```math
\tfrac12\int_n^{n+j}V+\tfrac14\int_{n+j}^{\bar n}V=\tfrac14\int_n^{n+j}V+\tfrac14\int_n^{\bar n}V ,
```
Theorem 7(b),(d) with $`\delta_0=\frac14`$, applied for each fixed end time $`\bar n`$ with the terminal weight $`B(\cdot,\bar n)`$, gives
```math
\sum_{j\ge0}𝔼_{(n,y)}\bigl[e^{-\frac12\int_n^{n+j}V}(\varphi_M\tilde u_B)(Y_{n+j},n+j)\bigr]\le C_M\tilde u_B(y,n).
```
* For $`𝒪B`$ use $`\mathrm{Gauss}(B(\cdot,n+i))(y',n+i-1)\le C\,𝔼_{(n+i-1,y')}[B(Y_{n+i},n+i)]`$ (Lemma 5(ii)) and $`V\le2`$.

*(3) Iteration.* Let $`B_1=𝟏[n\le n_S]`$ and $`B_2=𝟏[n\le n_S]\,\mathrm{Win}\,b`$; then $`b\le CB_2`$. As $`𝒳`$ is bounded and vanishes for $`n\ge\log\,S`$, $`𝒳\le\|𝒳\|_\infty\tilde u_{B_1}`$, and $`\tilde u_{B_1}\le n_S-n_0+1`$. Let $`q=C_M\theta_0`$. By (1) and (2), $`𝒳\le c_1\tilde u_{B_1}+c_2\tilde u_{B_2}`$ implies $`𝒳\le q(c_1\tilde u_{B_1}+c_2\tilde u_{B_2})+C\tilde u_{B_2}`$. After $`k`$ steps
```math
𝒳\le q^k\|𝒳\|_\infty\tilde u_{B_1}+C(1+q+\dots+q^{k-1})\,\tilde u_{B_2}.
```
For $`q\le\frac12`$ and $`k\to\infty`$ this is $`𝒳\le2C\tilde u_{B_2}`$, that is (10.8) with $`\epsilon=0`$.

*(4) The target.* Let $`𝗐`$ be the law in (C4) for $`d=\kappa\Delta`$, $`b'=\varepsilon_1\langle Z\rangle_1+\theta_0\kappaℳ\langle\Delta\rangle_1`$, and $`J_{\bar n}(y,n)=𝔼_{(n,y)}[e^{-\frac14\int_n^{\bar n}V}B_2(Y_{\bar n},\bar n)]`$. By (10.5) and (3), $`𝔼\langle\chi\rangle_1+𝔼\langle\chi_1\rangle_1\le C_M\theta_0\varphi_M\tilde u_{B_2}+Cb'`$. The terms $`i\le1`$ of (C4) are at most $`C_M\theta_0(\varepsilon_1+\kappaℳ)+C(\varepsilon_1+\theta_0\kappaℳ)`$ by (d) of Step 3. The others are at most
```math
C_M\theta_0\sum_{\bar n\ge n_*+1}\ \sum_{j=1}^{\bar n-n_*}\int𝗐\,\varphi_MJ_{\bar n}(\cdot,n_*+j)\;+\;C\sum_{j\ge1}\int𝗐\,\mathrm{Win}\,b'(\cdot,n_*+j).
```
By Theorem 7(a),(d) the inner sum is at most $`C_M\int𝗐\,B_2(\cdot,\bar n)`$. By Lemma 10 the two parts are at most $`\frac{C_M\theta_0}\kappa(\varepsilon_1+\kappaℳ)`$ and $`\frac C\kappa(\varepsilon_1+\theta_0\kappaℳ)`$. Together: $`ℳ\le C_M(\varepsilon_1/\kappa+\theta_0ℳ)`$. $`\square`$

*Why it works.* For $`k`$ insertions of $`\theta_0\varphi_M`$ at the times $`n=\tau_0\le\tau_1\le\dots\le\tau_k\le\bar n`$ the killing factors combine to $`e^{-\frac14\int_n^{\bar n}V}\prod_{i=1}^ke^{-\frac14\int_{\tau_{i-1}}^{\tau_i}V}`$. Theorem 7(b) says that each insertion costs at most a factor $`C_M`$, also if the path is weighted by its end point. So the series is geometric with ratio $`C_M\theta_0`$ (Khas'minskii's argument). The damping term is needed for the source $`\varepsilon_1\langle Z\rangle_1`$: the sum of $`\int𝗐\,\mathrm{Win}\langle Z\rangle_1`$ is controlled only for a path that is killed at the rate $`\kappa\Delta`$. This produces the factor $`1/\kappa`$.

## 4. Line-by-line notes

### (a) Section 8

* (8.1): with $`l^2=s𝖼`$, $`l'=\frac a2`$ and $`s𝖼'=la`$ one gets $`s(𝖼v')'=D^2v+\frac a2Dv`$ and $`2s(𝖼'v)'=2kv+2aDv`$. This is (8.1). $`ℛ[\alpha]=ℛ[G]=0`$, (8.2) for every $`C^2`$-function $`\Phi`$, and (8.5) are correct (also by computer algebra).
* $`|G|\le\alpha`$ for vector values: $`\alpha\pm\langle v,G\rangle`$ solves the linear equation and is $`\ge0`$ at $`s=0`$, for each unit vector $`v`$. Take the supremum over $`v`$.
* Lemma 11(i): let $`\beta=\alpha`$ or $`\beta=\alpha\pm\langle v,G\rangle`$, so $`0\le\beta\le2\alpha`$. Interior regularity on $`𝒞(P)`$ gives $`|D^2\beta|\le C\bar\alpha`$. Taylor's formula with the step $`\theta=c(\beta/2\bar\alpha)^{1/2}\le c`$ gives $`|D\beta|^2\le C\beta\bar\alpha`$. If $`\beta(P)=0`$, then $`D\beta(P)=0`$. The constant does not depend on $`v`$ or $`\nu`$.
* Lemma 11(ii): both comparison functions satisfy linear equations with a nonnegative source and nonnegative initial values. The interior estimate for $`\bar Q`$ uses times $`\ge n-1\ge n_1`$; this is the reason for $`n\ge n_1+1`$.
* Lemma 12: $`\frac{a^2}2\le\frac23`$, $`-4k\le8`$, $`\partial_nW\le2W`$, so the coefficient is at most $`12-N_2`$, and $`N=24`$ gives $`-12`$. The initial term is controlled on $`[n_1-1,n_1]`$ with $`N_2=0`$ and the factor $`e^{12}`$. Correct.

### (b) Section 9

* (9.3) is exact. I derived it by hand and checked it with my own computer algebra program, for generic $`\eta,\Psi`$ and two Gaussian variables. All terms with $`a`$ cancel in (10.4).
* Existence: Theorem 1.1 of Mantegazza and Martinazzi applies (circle, second order, smooth datum 0, $`\frac79\le\frac{1-\Theta}{1+\Theta}\le\frac97`$).
* The bound in $`H^2`$ is correct. It needs $`C\theta_0\le\frac12`$ with an absolute $`C`$, which is part of the assumption $`\theta_0\le c`$.
* Sure bound: on $`\{u>A_1\}`$ $`\eta,\eta',\eta''`$ vanish and only $`-\kappa\Delta u`$ remains, with the good sign.
* Start at the scale $`S`$: $`g_s\to0`$ uniformly in $`t`$, so $`|\hat p|\le A/2`$ for $`s\ge S/2`$, $`|\xi|\le R_*`$. There $`F(\cdot;0)=\langle\xi,G\rangle`$, so $`u=0`$ and $`U=\langle\xi,h_s\rangle`$ solve the law, and $`u=0`$ on $`[S/2,S]`$ by uniqueness.
* $`S`$ may depend on $`f,\lambda_0,A`$ and $`R_*`$: it only fixes where the construction starts and makes sums finite. No later constant contains it.
* Regularity in $`\xi`$ and $`t`$: differences and difference quotients of solutions satisfy linear parabolic equations with smooth coefficients, and $`S`$ is the same for all $`t`$ and all $`|\xi|\le R_*`$. This gives more than the lemma states (F1).

### (c) Section 10

* Step 1: (10.4) and (10.5) are correct in both cases $`\alpha|\langle\xi,Dg\rangle|\le A\bar\alpha`$ and $`>A\bar\alpha`$.
* Step 2: in (10.6) the number $`c_*`$ of (C3) depends on $`\xi`$, but $`\Delta`$ does not, and $`𝔼|c_*|\le Cℳ`$. Correct.
* Step 3: (a) to (d) are correct. In (d) one needs $`R_0\ge2M_1`$ and $`ℋ\le10`$, whatever the end time is.
* Steps 4 and 5 and the other questions on this section: see Section 3 above.
* The last assertion (Gaussian case): $`\alpha|\langle\xi,Dg\rangle|>A\bar\alpha`$ implies $`|\langle\xi,Dg\rangle|>\frac A{C_1}|Dg|`$. The Cauchy–Schwarz inequality gives $`𝔼X\le Ce^{-cA^2}\alpha|Dg|^2`$, with no dependence on $`\nu`$.

### (d) Lemma 15

* At a fixed place $`x\mapsto g^x`$ and $`x\mapsto\alpha Dg^x/(C_1\bar\alpha)`$ are functionals of norm $`\le1`$. So there are at most $`M_F(𝗇)+M_F(\lceil C_1𝗇\rceil)`$ active labels.
* The other labels contribute at most 1. The active ones contribute more than $`C_1(𝖺+1)`$, each at most $`C_1`$. So there are at least $`𝖺+2`$ active labels in $`𝖩`$, and the probability is at most $`\binom{𝖬}{𝖺+2}(𝗇/𝖭)^{𝖺+2}`$.
* Scaling: $`\langle\xi_{𝖩},Dg\rangle^2\le𝗇\sum_i|Dg^i|^2=𝗇𝖭|Dg|^2`$. One power of $`𝖭`$ is lost, so $`\varepsilon_1=C'𝖭^{-𝖺-1}`$. (10.2) holds, $`|h'|\le1`$ holds, and $`R_*\ge(𝗇𝖭)^{1/2}`$ cuts nothing off.
* $`|\partial_tf|\le1`$ is indeed not used in 9.2, 9.3 and Section 10.

### (e) Proposition 16

* (11.1) is an exact identity (by hand and by computer algebra).
* The only term with a sign is $`-2\int𝖼\lambda(\omega'-\dot{𝖥})^2`$, and $`\omega'-\dot{𝖥}=\partial_tu`$. It is kept on the left side. The part $`\Theta\,\partial_tu`$ of $`\dot{𝖥}`$ is absorbed by it, since $`2\Theta^2\le\frac1{32}`$. No other sign is used.
* $`𝒴`$ contains no $`\partial_tu`$. Its mean square is estimated with Chebyshev, Cauchy–Schwarz and Proposition 14 on cells. The local suprema of $`|\dot G|^2+\dot{\bar Q}^2`$ use times $`\ge n_0-2\ge n_1`$. Then Lemma 12 applies, because $`|\partial_tQ|\le2|\dot G|`$.

### (f) Section 12

* 12.1: $`|\phi^\tau|\le1`$ and $`\langle f,y_i^\tau\rangle=\langle f*_yp_\tau,y_i\rangle`$. So the norms do not increase, and $`\Pi\le\liminf\Pi^\tau`$. This covers all finite measures. $`\phi`$ needs to be Borel only.
* 12.2: the order $`f`$, $`s_0`$, $`R_*`$, $`S`$ is consistent.
* 12.3: the inf-convolution is $`A`$-Lipschitz in $`t`$ and keeps the constant $`CA`$ in $`y`$. $`|\partial_tU-\partial_t\widehat U|\le2𝔪𝟏[𝔪>A]`$ is correct. The maximal theorem is used only in $`t`$, where the measure is $`dt`$, because $`\lambda_{s_0}`$ does not depend on $`t`$. The choice $`p=cA^2`$ gives $`e^{-cA^2}`$.
* 12.4: correct. "In particular": for $`Ce^{-cA^2}\le\delta/2`$ the last term is $`\le\Pi/2`$, so $`K(\delta)=2CA(\delta)`$.

### (g) Section 0

* The remarks on weak\* continuity, $`\Pi\le\lambda(𝕋)`$, $`\Pi\le2\mu(𝒲)`$ and the conditional form of (0.4) are correct. The plan of the proof and the table of notation agree with the text.
* (H) means "GT space of cotype 2": yes, see Section 5.
* "As far as I know, it is not known whether (H) holds for $`𝕋^2`$ or $`ℝ^2`$" is fair. (H) implies cotype 2, and the cotype of $`ℱ(ℝ^2)`$ is called open in all sources that I read (Section 8). I also looked for a known negative answer and found none. The classical negative results on $`C^{(s)}(𝕋^n)`$ do not decide (H) (Section 8), and simple families do not contradict it (Section 5).
* No case of Bourgain's question is claimed.

### (h) Sections 20 to 22

* (20.1): the example is correct; the slope is about $`R/2`$. The argument of another AI agent is marked as unchecked and is not used. (20.2), (20.4), (20.5) are correct. (20.3) and (20.6) are marked as illustrations or as unused.
* Section 21 describes the limits correctly: births, strands which are not graphs, and $`\phi`$ which is only integrable. The remark that the constant depends on $`\delta/W_0`$ is correct.
* Section 22: the credits agree with the sources; for the rest see F4.

## 5. (H) means: GT space of cotype 2 (own proof)

Let $`X=ℱ(𝕄)`$, $`y_1,\dots,y_\nu\in X`$, $`u:\ell_2^\nu\to X`$, $`u(e_i)=y_i`$, $`\ell(u)=𝔼\|\sum\xi_iy_i\|`$. A 1-Lipschitz $`f=(f_i)`$ is the same as an operator $`T=(f_i):X\to\ell_2^\nu`$ with $`\|T\|\le1`$, and $`\sum\langle f_i,y_i\rangle=\mathrm{tr}(Tu)`$. So (H) says $`|\mathrm{tr}(Tu)|\le K\|T\|\,\ell(u)`$.

* **(H) implies cotype 2.** Given $`x_i\in X`$, take $`h_i\in B_{X^*}`$ with $`h_i(x_i)=\|x_i\|`$, $`\sum c_i^2=1`$ and $`Tx=(c_ih_i(x))_i`$. Then $`\|T\|\le1`$, and (H) gives $`\sum c_i\|x_i\|\le K\,𝔼\|\sum\xi_ix_i\|`$. Take the supremum over $`c`$. (Gaussian and Rademacher cotype 2 are equivalent.)
* **(H) implies GT.** Let $`T:X\to\ell_2^\nu`$, $`v:\ell_2^m\to X`$ with $`\|v\|\le1`$, and $`x_j=v(e_j)`$. Choose $`b_j`$ with $`\sum|b_j|^2=1`$ and $`\sum\langle Tx_j,b_j\rangle=(\sum|Tx_j|^2)^{1/2}`$, and let $`Bz=(\langle b_j,z\rangle)_j`$. Then $`\mathrm{tr}(TvB)=(\sum|Tx_j|^2)^{1/2}`$ and $`\ell(vB)\le\|B\|_{HS}=1`$. So $`\pi_2(T)\le K\|T\|`$. As $`X`$ has cotype 2, $`\pi_1(T)\le C\pi_2(T)`$ (Maurey).
* **Conversely**, $`|\mathrm{tr}(Tu)|\le\pi_2(T)\,\pi_2(u)\le C\|T\|\cdot C_2(X)\,\ell(u)`$.

The argument in [H, (5.4)] uses only (H), as the text says, and is correct.

**A test of (H) on $`𝕋^2`$** (not needed for the audit; it only shows that simple families do not refute (H)). Let $`y_i=\psi_i\,dx`$ with trigonometric polynomials $`\psi_i`$ of mean 0, $`V_i=\nabla\Delta^{-1}\psi_i`$ and $`𝗊=(\sum_i|V_i|^2)^{1/2}`$.

* Integration by parts gives $`\Pi\le\sqrt2\,\|𝗊\|_{L_1}`$.
* The norm of $`\psi\,dx`$ is $`\inf\{\|w\|_{L_1}:-\mathrm{div}\,w=\psi\}`$, and $`\nabla\Delta^{-1}\mathrm{div}`$ is of weak type $`(1,1)`$. So $`\|\nabla\Delta^{-1}\psi\|_{L_{1/2}}\le C\|\psi\,dx\|`$. For the Gaussian sum this gives $`𝔼\|\sum\xi_iy_i\|\ge c\,\|𝗊\|_{L_{1/2}}`$.

So such families can violate (H) only if $`\|𝗊\|_{L_1}`$ is much larger than $`\|𝗊\|_{L_{1/2}}`$. For the translation invariant families $`r_n\cos(2\pi n\cdot x)\,dx`$, $`r_n\sin(2\pi n\cdot x)\,dx`$ the function $`𝗊`$ is constant, and (H) holds with an absolute constant.

## 6. Theorem V on simple examples

* **$`\nu=1`$:** $`\Pi=\|y\|`$ and $`𝔼\|\xi y\|=\sqrt{2/\pi}\,\|y\|`$. The quotient is $`\sqrt{\pi/2}`$.
* **Point mass of size $`m`$:** $`\Pi=m\inf_c\int|\phi-c|\,dt`$ and $`\|\sum\xi_iy_i\|=m\inf_c\int|\langle\xi,\phi\rangle-c|\,dt`$. From $`\inf_c\int|g-c|\ge\frac12\iint|g(t)-g(t')|`$ follows $`\Pi\le\sqrt{2\pi}\,𝔼\|\sum\xi_iy_i\|`$, without a condition on $`\delta`$.
* **Two point masses at distance $`\varepsilon`$:** a Lipschitz function on the two lines is given by $`s=\frac12(f_1+f_2)`$ and $`d=f_1-f_2`$ with $`|d|\le\varepsilon`$, $`|d'|\le2`$. Interpolation at points of distance about $`\varepsilon`$ shows that the free space of the two lines is isomorphic to an $`L_1`$-space, uniformly in $`\varepsilon`$ and in the masses. So (H) holds there with an absolute constant. For opposite $`\phi`$ the number $`\Pi/\lambda(𝕋)`$ is small, but $`𝔼\|\cdot\|`$ is small in the same proportion. No contradiction.
* **$`\phi_i=\nu^{-1/2}r_i(t)`$ (Rademacher functions), any $`\lambda`$:** $`\Pi=\lambda(𝕋)`$ and $`\lambda(𝕋)/\sqrt{2\pi}\le𝔼\|\cdot\|\le\sqrt{2/\pi}\,\lambda(𝕋)`$.

## 7. Computations (they are not proofs)

All programs are my own; they are in `checks/plane-uniform-moduli-audit-2` with their logs.

| Test | Result |
|---|---|
| Exact computer algebra (`cas_check.py`, `cas_energy.py`) | (1.1), (1.2), (3.8), (3.9), (3.13), (8.1), $`ℛ[\alpha]=ℛ[\alpha g]=0`$, (8.2), (8.5), both identities of Lemma 12, (9.3), (10.4), (11.1): all hold |
| Prop. 14, Gaussian $`\xi`$, masses 1 to $`10^{-10}`$, up to 7 variables (`stress_prop14.py`, log `stress14.log`, 42 cases, $`A=2,3`$; `random14.py`, 150 cases, $`A=2`$) | $`ℳ\le0.018\,𝔼[\zeta^2;\lvert\zeta\rvert>A]`$, $`\zeta`$ standard Gaussian; no growth with the number of scales |
| Prop. 14 for random signs of size 1.5, 4, 40 and for sets of labels (`general_xi.py`) | $`ℳ/\varepsilon_1\le0.68`$ (with $`C_2=1`$); for labels it falls when $`𝖭`$ grows |
| (10.8) at every place (`majorant2.py`, 30 cases) | $`𝔼\langle Du\rangle_1\le0.085\,\tilde u`$ where $`\tilde u>10^{-6}`$ |
| Step 3(c),(d) and Theorem 7(a) with killing (`linear_ops.py`) | constants $`\le7.2`$ for up to 34 e-folds of scales; without killing $`\int\alpha`$ grows from 23 to 39 |
| Props. 14 and 16 together (`slope_t.py`), $`A=1,2,3`$ | largest quotient of the two integrals in Prop. 16: $`3.8\cdot10^{-3}`$, $`4.6\cdot10^{-6}`$, $`5.9\cdot10^{-9}`$ |
| Theorem V, exact finite optimization for 1 to 16 lines (`thmV_examples.py`) | $`\Pi/𝔼\lVert\cdot\rVert`$ between 1.24 and 1.42 |
| The same with gradient ascent over $`\phi`$ (`thmV_search.py`) | $`\Pi/𝔼\lVert\cdot\rVert\le1.50`$ |
| (20.1), (20.3) (`remarks20.py`) | $`\sup\lvert D\log\,\alpha\rvert\le2.3`$; constants of Theorem 7(a),(b) for $`\delta_0=\frac12`$: $`\le3.8`$ |
| Lemma 2 (`check_lemma2.py`) | $`\lvert m-y\rvert\le1.77\,l`$ for a resolved start |
| (H) on $`𝕋^2`$, translation invariant families with up to 398 frequencies (`h_torus_test.py`) | $`\Pi/𝔼\lVert\cdot\rVert\le3.8`$, with a rough lower bound for $`𝔼\lVert\cdot\rVert`$ |

Three observations:

* For $`K_1\le2`$ my scheme broke down because $`|\Theta|>1`$, and then the equation is not parabolic. This is outside of the assumption $`\theta_0\le c`$. So some assumption of this kind is needed.
* The first run of the test of (10.8) showed very large quotients. All of them were at places with $`\tilde u<10^{-10}`$, where $`𝔼\langle Du\rangle_1\approx10^{-11}`$ is the tolerance of my Newton iteration. This is not a counterexample.
* `refine.log` shows $`|m-y|/l\approx2.29>2`$ at the first scale, although Lemma 2 says $`\le2`$. This is an artefact of one large implicit step from $`s=0`$. With a start at $`s=10^{-12}`$ or smaller the maximum is 1.77 (`check_lemma2.log`). In the same way $`\min𝔭`$ is slightly negative on coarse grids ($`-0.026`$) and tends to 0 under refinement ($`-0.0017`$). So Lemmas 1 and 2 are not contradicted.

## 8. Literature (each source read at the place cited, 30 and 31 December 2026)

* C. Mantegazza, L. Martinazzi, arXiv:1010.0733v3, Theorem 1.1: quoted correctly, hypotheses satisfied in Lemma 13.
* N. V. Krylov, arXiv:math/0511731v1, Theorems 2.1 and 2.4; S. Menozzi, A. Pesce, X. Zhang, arXiv:2006.07158v1, Theorem 1.2: the statements are what Sections 2 and 5 use. (Their use belongs to the other part of the audit.)
* A. Naor, arXiv:1809.02376v1, Question 7, and A. Andoni, A. Naor, O. Neiman, arXiv:1509.08677v1, Section 1.5: described correctly.
* S. Dilworth, D. Kutzarova, M. Ostrovskii, T. Speckhofer, arXiv:2609.31542v1, Section 1: the cotype problem is called open there. Correct.
* J. Bourgain, Studia Math. 77 (1984), 245–253, open copy at matwbn.icm.edu.pl: the sentence quoted from p. 245 is verbatim, and Theorem 1 is described correctly.
* Additional support, not cited in the text: L. García-Lirola, G. Grelier, arXiv:2207.06108v2, Section 5, calls the question whether $`ℱ(ℝ^n)`$ has a nontrivial cotype "a long-standing open problem".
* Not cited in the text: S. V. Kislyakov, D. V. Maksimov, D. M. Stolyarov, arXiv:1209.2078v2 (13 December 2012), p. 2. They recall that for $`n\ge2`$, $`s\ge1`$ the bidual of $`C^{(s)}(𝕋^n)`$ is not a complemented subspace of a Banach lattice. Their proof (Section 2.2) uses an operator on the annihilator of the space of smooth functions, for $`C^{(1)}`$ the divergence-free measures. It says nothing about operators on $`ℱ(𝕋^2)`$, so it does not decide (H).
* The version dates of the arXiv papers in Section 22 are correct.

## 9. Not checked

* Sections 1 to 7, whose statements were taken as given.
* The proofs of Theorem M and of the Corollary (Part 5).
* [D], which was not available, and the proofs in [S] and [H], except (5.4) of [H].
* The statements of Section 22 on earlier checks (F4).
