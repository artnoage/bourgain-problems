*Report of an AI agent (Grok Bot using Grok Build), 30 and 31 December 2026, that had no part in writing the text. No human has checked it. The object is Sections 13 to 19 of the audited version of `NOTE-FLOWS-ARBITRARY-SLICES.md`, and the audited version of `NOTE-LAW-IN-A-BOX.md`. The findings F1 to F4 are carried out in the published versions, F2 and F4 with the public names of the texts. Section 5 contains second derivations of Proposition 21 (in the mass coordinate), of (2.4) in the second text, of the limit in 18.4 and of 18.5. Sections 1 to 12 of the first text are taken as given; `AUDIT-PLANE-UNIFORM-MODULI-1.md` and `AUDIT-PLANE-UNIFORM-MODULI-2.md` are about them. sha256 of the original report: 1430d2049eea2d07655dad57e5f6200a83dcb4dea504a9f9a5647d9f445364b4.*

# Audit, part 3: [V], Sections 13 to 19 (moving strands, Theorem M, Corollary), and [B] (Proposition B)

(Written by an AI agent, 30–31 December 2026; no human has checked this report.)

**Object.** The audited versions of four texts. The sha256 of all four files agree with the numbers that were given to me. [V] = `NOTE-FLOWS-ARBITRARY-SLICES.md`, [B] = `NOTE-LAW-IN-A-BOX.md`, [R] = `NOTE-REDUCTION-TO-ARCS.md`, [P] = `NOTE-PLANE-UNIFORM-MODULI.md`. I did not look into other texts of the authors, and I did not look for reports of the AI agents that had checked the texts before.

## 1. Result

I found no mathematical error and no gap in my part. Every statement holds as it is formulated, if Sections 1 to 12 of [V] are taken as given. The four findings in Section 2 are editorial: one missing half-sentence in [V], 13.1, and three places in the text of [B]. They change no statement, no constant and no later use.

| Item | Verdict |
|---|---|
| [V] Section 13: data, (13.1) to (13.5), use of Part 3 for $`\lambda`$ depending on $`t`$ | VALID WITH MINOR FIXES (F1) |
| [V] Lemma 17 | VALID |
| [V] Lemma 18, with (14.1), (14.2), (14.3) | VALID |
| [V] Lemma 19 | VALID |
| [V] Lemma 20 | VALID |
| [V] Proposition 21 (exact identity (16.2)) | VALID |
| [V] Theorem 22 | VALID |
| [V] Proposition 23 | VALID |
| [V] Theorem M(a), labels (Section 18) | VALID |
| [V] Theorem M(b), Gaussian version (Section 18) | VALID |
| [V] Corollary, (0.7) (Section 19) | VALID |
| [B] Proposition B: (V0), (V1), (V1′), (V2), (V3), with (2.1) to (2.5), (3.1), (3.2) | VALID |
| [B] Remarks 1, 2, 3 | VALID |
| [B] as a text | VALID WITH MINOR FIXES (F2, F3, F4) |
| [P] Theorem 1.2 as a quotation of [B] | VALID (it follows) |
| **My part as a whole** | **VALID WITH MINOR FIXES** (editorial only) |

All verdicts are conditional on Sections 1 to 12 of [V], in particular on Lemmas 1 to 3, 11 and 13, Proposition 14 and Lemma 15, which other auditors check.

## 2. Findings

**F1 ([V], 13.1, display (13.2); minor).** (13.2) states $`|DQ|\le C`$ for all $`n`$ and cites Lemma 11. Lemma 11(ii) states this bound only for $`n\ge n_1+1`$, but the proof of Lemma 19(ii) needs it for $`n`$ between $`n_1`$ and $`n_1+1`$, too. The claim is true: $`DQ=2\langle g,DG\rangle-|g|^2D\alpha`$ and Lemma 11(i), which has no restriction on $`n`$, give $`|DQ|\le C(\alpha\bar\alpha)^{1/2}\le C`$. *Corrected text,* after (13.2): "($`|DQ|\le C`$ holds for all $`n`$, by Lemma 11(i) and $`DQ=2\langle g,DG\rangle-|g|^2D\alpha`$.)"

**F2 ([B], header; bibliographic).** The header cites [V] under an internal name, with the checksum of an earlier version. So the reader cannot see that [B] rests on the text which is audited now. I checked every item that [B] uses (10.1, Lemma 15, (13.1), (13.5), Section 16, (17.1), Proposition 23 with its proof, 18.1 to 18.5, (18.1), the number $`A_2`$ in 18.2, Section 19): it has the same number and the needed content in the audited version. *Corrected text:* "Supplement to the text [V] = `NOTE-FLOWS-ARBITRARY-SLICES.md`, sha256 `72413a97423ea090d35ed50c4fe591c9ec5cdffbe7b2994a4ed10224e08f5cf6`; its numbering and notation are used, …"

**F3 ([B], Section 2, first sentence; cosmetic).** The condition $`1/\varepsilon\ge(𝗇𝖭)^{1/2}`$ "so that no $`J`$ is cut off" is superfluous. For labels [V], 18.2, takes $`R_*=(𝗇𝖭)^{1/2}=|\xi_J|`$, whatever $`\varepsilon`$ is. The condition does no harm. *Corrected text:* "Let $`\varepsilon>0`$ be small. (For labels $`R_*=(𝗇𝖭)^{1/2}=|\xi_J|`$ in [V], 18.2, so no $`J`$ is cut off.)"

**F4 ([B], comment (2); cosmetic).** It refers to an unpublished letter, which is not in the package. The four properties are stated in [P], Theorem 1.2. *Corrected text:* "In the notation of [P], Theorem 1.2: (L1) = (V0), (L2) = (V1), (L3) = (V2), and (L4) follows from (V3)."

## 3. What was taken as given

- Sections 1 to 12 of [V]. I read the statements and the proofs that Part 5 uses, in order to see what they give when $`\lambda_0`$ depends on $`t`$; I did not referee them.
- Standard facts: the maximum principle and interior estimates for linear parabolic equations, the maximal theorem, McShane's theorem, Riesz's theorem. They are quoted with the right hypotheses where Part 5 and [B] use them.

## 4. The check, in eight groups of questions

### (a) Section 13

*Scaling to the period $`𝗉`$.* With $`y=𝗉\tilde y`$, $`s=𝗉^2\tilde s`$, $`h=𝗉\tilde h`$, $`U=𝗉\tilde U`$, $`l=𝗉\tilde l`$ the equations for $`\lambda`$, $`h`$, $`\alpha`$, $`\bar Q`$ and $`U`$ are invariant, and $`\lambda,𝖼,D,a,k,\alpha,g,\hat p,u,\Theta`$ and the cells do not change. $`s_0/𝗉^2\le1`$, so Parts 1 to 3 apply, and none of their constants depends on $`s_0`$.

*(13.1), (13.2).* Correct, with F1. The bounds in (13.2) hold for each $`t`$, because each of them is a statement about one $`t`$.

*13.2.* On $`𝒵^*(P)`$ the length $`l`$ changes by at most $`e^{\sqrt3}`$ in $`y`$ and by at most $`e^{4/3}`$ over two units of $`n`$. Since $`\lambda=s^2/l^4`$ and $`W=s^2/l^2`$, all three functions are comparable with their values at $`P`$.

*What is used from Part 3 when $`\lambda`$ depends on $`t`$.*
1. For each fixed $`t`$: Lemmas 1 to 3, 11 and 13, Proposition 14 and Lemma 15. Section 10 works with one $`t`$ and uses only $`\lambda_0(t,\cdot)`$ and $`h=𝐟(t,\cdot)`$; the bound $`|\partial_tf|\le1`$ is not used there. So (13.4) and (13.5) hold for every $`t`$ with the same constants.
2. As qualitative facts: $`U`$, $`u`$ and their $`y`$-derivatives are $`C^1`$ in $`t`$, and $`u=0`$, $`U=\langle\xi,h\rangle`$ for $`s\ge S`$ with one $`S`$ for all $`t`$. I went through the proof of Lemma 13. The coefficients of (9.3) are smooth in $`t`$. The convergence for $`s\to\infty`$ is uniform in $`t`$, because $`\lambda_0`$ is bounded below and $`\Lambda`$ does not depend on $`t`$. The argument with difference quotients is unchanged.
3. Lemma 12 and Proposition 16, which belong to a $`\lambda`$ that does not depend on $`t`$, are not used. Lemmas 17 to 20 and Proposition 21 replace them.

*(13.5).* Lemma 15 is formulated for any normed space and for linear maps that depend on a parameter. $`x\mapsto\partial_yh^x_s/\alpha`$ at a place has norm at most 1. The supremum is over all places, and $`C'`$ does not depend on $`\lambda_0,s_0,\varepsilon,𝗉,t`$.

### (b) Section 14

*Lemma 17.* (i) $`\partial_s(𝗏\lambda)=\frac12(𝖼(𝗏\lambda)')'`$ and $`\partial_s\partial_t\lambda=\frac12(𝖼\,\partial_t\lambda)''`$; so $`\zeta=\partial_t\lambda+(𝗏\lambda)'`$ solves $`\partial_s\zeta=\frac12(𝖼\zeta)''`$ with $`\zeta_{s=0}=0`$, and $`\zeta=0`$. (ii) The equation for $`𝗏`$ has no term of order zero. (iii) $`\frac d{ds}\int\lambda𝗏^2=-\int𝖼\lambda|𝗏'|^2`$; I recomputed the three partial integrations.

*(14.1)* follows from (i) and the product rule. $`|\dot Q|\le2|\dot G|+|\dot\alpha|\le\sqrt5\,\Sigma_0`$.

*Lemma 18.* Applying $`𝖣_t`$ to $`\partial_sh=𝖼h''-2𝖼'h'`$ gives the additional terms $`-\frac32𝖼𝗏''G-\frac32𝖼𝗏'G'+\frac32𝖼'𝗏'G`$, and this is $`-\frac32\lambda^{-1}(𝖼\lambda𝗏'G)'`$. The energy identity is $`\frac d{ds}\int\lambda|\dot h|^2=-2\int𝖼\lambda|\dot h'|^2+3\int𝖼\lambda𝗏'\langle\dot h',G\rangle`$. The source is absorbed with $`|G|\le17`$ and Lemma 17(iii). The initial values are $`\dot h=\partial_t𝐟+𝗏_0𝐟'`$, $`\dot m=𝗏_0`$.

*(14.2), (14.3).* Correct; the rule for $`ℛ[𝖣_t\varphi+𝗏'\varphi]`$ is correct, also if a primitive of $`\varphi`$ exists only locally.

*Lemma 19.* In (i) the sum over the coordinates of $`𝐟`$ is harmless, because $`\sum_i\sup|D^jG_i|^2\le C\,\mathrm{av}^*|G|^2`$. In (ii) the times in $`𝒵^*(P)`$ are at least $`n_1+1`$ for $`n'\ge n_0`$, and the bounds for $`D\bar Q`$, $`D^2\bar Q`$ hold from $`n_1+\frac12`$ on (with F1).

*For each $`t`$ separately?* Yes. For fixed $`t`$ the functions $`𝗏,\dot h,\dot m,\dot{\bar Q}`$ solve closed linear equations in $`(s,y)`$, whose initial values are determined by $`\lambda_0,𝗏_0,\partial_t𝐟,𝐟'`$ at this $`t`$. No integration over $`t`$ is used before Section 18.

### (c) Sections 15 to 17

*Lemma 20.* In (15.1) the terms with $`a`$ cancel, and the coefficient is $`1-\frac72k\le8`$. $`𝖪'`$ takes the source $`\frac32𝒟(𝗏'\bar Q)`$, so in (15.2) no derivative falls on $`𝗏'`$ or $`\bar Q`$. At $`n_1`$ we have $`\bar Q=Q`$ for all $`(t,y)`$, hence $`\dot{\bar Q}=\dot Q`$ there. $`8-48+24=-16`$ is right. The initial term is bounded by Lemma 19(i) at $`n'=n_1`$ and Fubini's theorem.

*Proposition 21.* Checked in four ways: by hand; with a computer algebra system (the equation for $`\omega`$, the formula for $`\omega'-𝖧`$, and the energy identity as a total derivative); numerically in the nonlinear regime (Section 6); and by a second derivation (5.1).

*Theorem 22.* $`𝖣_t𝖥=\Theta𝖣_tu+𝒴`$ is correct. For the square, $`(x+y)^2\le2x^2+2y^2`$ and $`|\Theta|\le\frac18`$ give $`\frac1{32}𝖾^2+4𝒴^2+\frac{373}{128}|𝗏'|^2(𝖥^2+u^2)`$, so the constant 8 is more than sufficient; after absorption the factor is 16.

*Proposition 23.* Off $`ℬ`$ one has $`\eta(u)\Psi(\hat p)=\hat p`$ and $`\eta(u)\Psi'(\hat p)=1`$, so $`𝖥`$ and $`𝒴`$ are supported on $`ℬ`$ up to $`C|u|`$ and $`C|u|\Sigma`$. In the Gaussian case one uses fourth moments and the concavity of the square root on a cell. For labels $`|\hat p_{𝖩}|\le𝗇`$ and $`|\langle\xi_{𝖩},\dot G\rangle|^2\le𝗇𝖭|\dot G|^2`$; this costs the factor $`𝖭`$, which the exponent $`-𝖺-1`$ in (13.5) pays for. $`ℰ`$ does not depend on $`\xi`$, and $`\Sigma`$ does not either; this makes Step 2 possible. The Fubini argument is correct for periodic functions, also if a cell is longer than the period. The first estimate (17.1) holds for each $`t`$ and each $`n_*\ge n_0`$, the second one for each $`t`$.

### (d) Section 18

*Smooth data.* Folding and mollification keep $`\mathrm{Lip}_t`$ and $`\mathrm{Lip}_y`$. Crossing strands and arbitrary slices do no harm, because only $`\lambda_0`$ and the momentum $`\lambda_0𝗏_0`$ enter; the momentum is a sum over strands, and $`|𝗏_0|\le1`$ as a mean of velocities. The flow need not be bounded in $`y`$: one works with the strands in $`𝒲_\varepsilon`$, which stay in $`[-\ell+1,\ell-1]`$, also after mollification, and every fixed strand belongs to $`𝒲_\varepsilon`$ for small $`\varepsilon`$. The background $`\mu(𝒲)/𝗉`$ gives $`\lambda_0>0`$ and $`\Lambda\le2\mu(𝒲)`$.

*Order of the choices.* $`\kappa,K_1`$ (absolute), $`A`$, $`\varepsilon`$, the data, $`R_*`$, $`s_0`$, $`S`$, the law, $`n_*`$. There is no circle: the choice of $`s_0`$ involves only $`\lambda_0,𝐟,R_*`$, no estimate depends on $`s_0`$, and $`n_*`$ is chosen last.

*The scale $`n_*`$.* The second estimate (17.1), integrated over $`t`$, gives by the mean value in $`n`$ one $`n_*\in[n_0,n_0+1]`$ for all $`t`$ and $`\xi`$. The first estimate holds at every $`n_*`$.

*(18.1).* Put $`y=Y_w^\varepsilon(t)+z`$ and use $`\sum_j\int\varrho_\varepsilon\,d\mu\le\lambda_0\le2\lambda_{s_*}`$. The velocity error $`|\dot Y^\varepsilon_w-𝗏|\le2`$ is multiplied by $`T'`$, which is small by the choice of $`n_*`$.

*18.3, 18.4.* The local bounds are uniform in $`\varepsilon`$. The claim in 18.4 holds for every $`w`$, uniformly in $`|z|\le\varepsilon_j`$: the composition with $`Y_w`$ is reduced to step functions with rational values, and the Lipschitz constant $`A_\xi`$ in $`y`$ is in $`L^2(ℙ)`$. Riesz's theorem gives $`\omega`$. A countable dense set of functions $`\varphi`$ gives the weak derivative for almost all $`(\xi,w)`$. $`L^2(\mu)`$ need not be separable for this.

*Is absolute continuity proved?* Yes. For almost all $`(\xi,w)`$ the function $`t\mapsto T_\xi(t,Y_w(t))`$ has a weak derivative in $`L^2(0,1)`$, so it agrees almost everywhere with an absolutely continuous function $`\tilde T_\xi(\cdot,w)`$. By (18.2) $`U_\xi(t,Y_w(t))=f_\xi(t,Y_w(t))+\tilde T_\xi(t,w)`$ for all $`t`$.

*All $`t`$.* For two strands the inequality with $`A_2`$ holds for almost all $`t`$, hence for all $`t`$ by continuity. The essential infimum is finite, $`A_2`$-Lipschitz in $`y`$ for every $`t`$, and Borel. "$`\le`$" in (18.2) uses that $`(Y_w,\tilde U_\xi(\cdot,w))`$ lies in the support of the image measure in $`C([0,1])^2`$; this is true for almost all $`w`$, because the space is separable, and it gives all $`t`$ at once.

*Every $`𝖩`$.* Each $`𝖩`$ has positive probability, so no $`𝖩`$ is lost in a null set. $`U_{𝖩}`$ exists for every $`𝖩`$, with the constant $`A_2=CA(𝖺)`$ in $`y`$ at every time. The version conditional on $`i\in𝖩`$ costs the factor $`𝖭/𝗇`$, as stated.

### (e) Section 19

- For bounded $`A`$ (0.7) is trivial, because $`\Pi\le2\mu(𝒲)`$.
- *Extension.* On the good set the comparison goes along the strand $`w`$ to the time $`t_1`$ and then laterally by (18.2) at the time $`t_1`$. So (18.2) for all $`t`$ is really needed. The result is $`(1+C)A`$-Lipschitz for the metric $`|t-t'|+|y-y'|`$, and McShane's theorem applies.
- *Comparison of the derivatives.* On the good set the two absolutely continuous functions agree, so their derivatives agree at density points. Elsewhere both derivatives are bounded by $`C𝔪_\xi`$.
- *Bad points.* $`𝔪𝟏[𝔪>A]\le2𝔪_1𝟏[𝔪_1>A/2]+2𝔪_2`$ is correct. The choice $`p=c_0A^2\ge2`$ with small $`c_0`$ gives $`Ce^{-cA^2}`$.
- $`y_i\inℱ(𝒮)`$ (remark after the Corollary). Correct: for smooth $`\phi_i`$ with bounded support the functional is weak\* continuous on bounded sets by dominated convergence, hence weak\* continuous by the Krein–Šmulian theorem; the general case follows by approximation in $`L_1(dt\times\mu)`$.
- *Small $`\Pi`$.* (0.7) keeps the additive term $`Ce^{-cA^2}\mu(𝒲)`$, so it says nothing if $`\Pi`$ is much smaller than $`\mu(𝒲)`$. The text does not claim more: the second assertion assumes $`\Pi\ge\delta\mu(𝒲)`$, and then $`Ce^{-cA^2}\le\delta/2`$ lets one absorb the term.

### (f) [B]

*Scaling.* (V1) gets $`c_1^2L`$. (V1′) gets $`c_1^3L^2(1+K/c_1)^2=c_1(c_1+K)^2L^2\le(c_1+K)^3L^2`$. (V3) gets $`c_1L(1+K/c_1)`$. $`\tilde f^x`$ is $`\|x\|/c_1`$-Lipschitz in $`\tilde t`$, which is allowed because $`c_1\ge1`$. (V0) and (V2) are invariant, so $`A`$ does not depend on $`c_1`$.

*Auxiliary strands.* $`m^+(𝒲^+)=2m(𝒲)`$; the enlarged family is a flow without births. The factor 2 enters only $`C'`$.

*(2.1), (2.2), (2.3).* (2.1) is a further condition on $`s_0`$, and no constant depends on $`s_0`$. The mean over $`[n_0,n_0+1]`$ replaces $`n_*`$ correctly: $`\lambda_0\le2\lambda_s`$ and the bound for the slope hold for all $`s\in[s_0,es_0]`$, the first estimate (17.1) holds for every $`n`$, and the second one is an integral over exactly this interval. 18.3 to 18.5 use only (18.1), the Lipschitz constant in $`y`$, and linearity.

*(2.4) and (2.5) at every place.* This is correct, also far from all strands. $`|T_J'|\le C'𝟏_{ℬ}+C|u|`$ holds at each point. The two bounds in (13.5) are suprema over all places $`(y,n')`$, $`n'\ge n_0`$, with constants that do not depend on $`\lambda_0`$. A cell is measured with $`dy/l`$, so $`\lambda`$ does not enter (2.5) at all. In the passage from (2.5) to (2.4) the density does not appear either: $`l\le\varepsilon`$ gives $`|y_1-z|\le\varepsilon`$, and $`l(z)\le e^{1/\sqrt3}l(y_1)<2l(y_1)`$ on the cell. The norms $`\langle\cdot\rangle_1`$ are not normalized (the cell has mass 2); the factors in the proof agree with this. Second derivation: 5.2.

*The limit.* The set of all $`J`$ is finite, so one sequence $`\varepsilon_j`$ and one set $`𝒲^0`$ of full measure serve all $`J`$. (3.1) gives (V0) and (V1). The measure $`m^+`$ on the auxiliary strands is equivalent to Lebesgue measure, so $`Y\equiv y`$ is in $`𝒲^0`$ for almost every $`y`$, and (3.2) is (V1′) with $`(1+K)^2`$.

*Continuity.* Each auxiliary strand in $`𝒲^0`$ carries a continuous function of $`t`$, these strands are dense, and $`U_J`$ is $`A`$-Lipschitz in $`y`$; this gives continuity in $`(t,y)`$.

*(V2) for every $`t`$.* $`W_J(t,\cdot)=T_J(t,\cdot)`$ for almost every $`t`$; the norm of $`L^1(E)`$ is weakly lower semicontinuous; this gives the bound for almost all $`t`$ and rational $`y,y'`$, and continuity gives all $`t,y,y'`$. The oscillation follows by differentiation in $`y`$ at fixed $`t`$ and integration.

*(V3).* With $`\delta=𝖭^{-𝖺}`$ the three terms are $`(A+𝗇)𝖭^{-𝖺}`$, $`C'(1+K)𝖭^{-3𝖺-1}`$ and $`𝖭^{𝖺/2}\cdot C'(1+K)𝖭^{-3𝖺/2}`$. So the exponent $`3𝖺`$ is what is needed.

*Is $`A`$ independent of $`𝗇`$, $`M_F`$ and $`c_1`$?* Yes. $`A=C\bigl(1+C_1(3𝖺+1)\bigr)`$ with absolute $`C,C_1`$.

*Remarks.* Remark 1 is correct (total mass $`k_0`$). Remark 2 is correct: the balls fit, every $`J`$ contains a set $`\tau`$ of $`k`$ labels, $`\mathrm{osc}\,W_J\ge(k-A)r`$ on its ball, and $`𝖭^{-k/2}\le C𝖭^{-𝖺}`$ forces $`k\ge2𝖺`$. Remark 3 and the factor $`\sqrt2`$ for the $`\ell_1`$-metric are correct.

### (g) Comparison with Theorem 1.2 in [P]

The quotation follows, with $`𝖺=12`$, $`c_1=1`$, $`K=1`$.

- (L1) is (V0), since $`f_J+W_J=U_J`$. (L2) is (V1); $`𝒲`$ is finite with $`m_w>0`$, so "almost every $`w`$" is "every $`w`$". (L3) is (V2). (L4) is (V3) with $`c_1+K=2`$.
- $`𝒳_0=\mathrm{Lip}_0(ℝ^2)`$ with the Euclidean metric. In rotated coordinates a function of norm at most 1 is 1-Lipschitz in $`t`$ and in $`y`$, and $`x\mapsto f^x`$ is linear. The condition on $`M_F`$ in (0.1) of [P] is the one in 10.1 of [V].
- $`\bar A=A(12)`$ is absolute, and $`C'=C'(n,M_F)`$.
- *Use in [P], 4.2.* $`L=10\,\ell(P)`$, and the points within $`5\,\ell(P)`$ of $`P`$ satisfy $`|y-y_P|<6\,\ell(P)\le L`$, so (4.4) follows from (L3) and (L4). If $`P`$ has no active points, [P] takes $`W^P=0`$, so $`m(𝒲)>0`$ holds whenever the law is used.

### (h) Remark 2 of [B] and the fixed exponent in [P]

These are consistent. Remark 2 excludes one $`A`$ for all exponents $`𝖺`$. [P] fixes $`𝖺=12`$ first; then $`\bar A=A(12)`$ is a number, and $`A_*,A_0`$, $`n`$ and all later parameters are chosen after it. [P] loses only fixed powers of $`N`$: the threshold $`N^{-4}`$ in the definition of $`B_k`$ ($`N^{-12}`$ becomes $`N^{-8}`$ in Lemma 4.2), and a square root and a factor $`N/n`$ for conditioning on $`l\in J`$ in the proof of (P2) ($`N^{-12}`$ becomes $`N\cdot N^{-6}=N^{-5}`$). No exponent of $`N`$ in [P] depends on $`\bar A`$.

### General points

- No constant is used before it is chosen, and no constant depends on $`\varepsilon,𝗉,s_0,R_*,S,t`$, on $`\dim\,𝖤`$, or on the flow.
- I found no unstated assumption of genericity or smallness, and no sentence in Sections 13 to 19 or in [B] that is stronger than what is proved.
- These sections and [B] claim nothing about Bourgain's question. [V], Sections 0 and 21, say explicitly that no case of it is decided, and that is correct.

## 5. Second derivations

### 5.1. Proposition 21 in the mass coordinate

By Lemma 17(i) and $`\partial_s\lambda=-(𝖼'\lambda)'`$ the form
```math
dz=\lambda\,dy-\lambda𝗏\,dt-\lambda𝖼'\,ds
```
is closed; the third condition is $`\partial_s(\lambda𝗏)=\frac12(𝖼(\lambda𝗏)')'=\partial_t(\lambda𝖼')`$. So $`z`$ is a coordinate that grows by $`\Lambda`$ over one period, and
```math
\partial_t|_z=𝖣_t,\qquad\partial_s|_z=\partial_s+𝖼'\partial_y,\qquad\partial_z=𝖼^2\partial_y
```
commute. In particular $`𝖣_t𝖼=\frac12𝗏'𝖼`$. In these coordinates (16.1) becomes
```math
T_z=𝖼^2(u+𝖥),\qquad-\partial_s|_zT=\partial_z\bigl[𝖼^{-1}(u-𝖥)\bigr].
```
Apply $`𝖣_t`$, which commutes with $`\partial_z`$ and $`\partial_s|_z`$:
```math
\begin{aligned}
\omega_z&=𝖼^2\bigl[𝖣_tu+𝖣_t𝖥+𝗏'(u+𝖥)\bigr]=:𝖼^2(𝖾+𝖧),\\
-\partial_s|_z\omega&=\partial_z\Bigl\{𝖼^{-1}\bigl[𝖣_tu-𝖣_t𝖥-\tfrac12𝗏'(u-𝖥)\bigr]\Bigr\}=:\partial_z\bigl[𝖼^{-1}(𝖾-𝖧)\bigr].
\end{aligned}
```
These two equations determine
```math
𝖾=𝖣_tu+\tfrac34𝗏'𝖥+\tfrac14𝗏'u,\qquad𝖧=𝖣_t𝖥+\tfrac14𝗏'𝖥+\tfrac34𝗏'u ,
```
that is, the $`𝖾`$ of Theorem 22 and the $`𝖧`$ of Proposition 21. This explains the coefficients $`\frac14,\frac34`$. Hence
```math
-\frac d{ds}\int\omega^2dz=2\int\omega\,\partial_z\bigl[𝖼^{-1}(𝖾-𝖧)\bigr]dz=-2\int𝖼\,(𝖾^2-𝖧^2)\,dz .
```
Since $`\omega=0`$ for $`s\ge S`$, $`dz=\lambda\,dy`$ and $`𝖼\lambda\,ds=W\,dn`$, integration over $`s`$ is (16.2). $`\square`$ (All 15 identities of this derivation are also confirmed by computer algebra.)

### 5.2. (2.4) of [B] by disjoint cells

Fix $`t`$ and $`y<y'`$. Choose $`y=z_0<z_1<\dots<z_m`$ with $`\vartheta_{n_0}(z_{i-1},z_i)=2`$ and $`z_{m-1}<y'\le z_m`$. Let $`P_i=(y_i,n_0)`$, where $`y_i`$ is the midpoint of $`[z_{i-1},z_i]`$ with respect to $`\vartheta_{n_0}`$. Then $`[z_{i-1},z_i]\times[n_0,n_0+1]`$ is exactly the cell $`𝒵(P_i)`$, and $`\frac12l(P_i)\le l(\cdot,n_0)\le2l(P_i)`$ there. By (2.5)
```math
𝔼_J\iint_{𝒵(P_i)}|T_J'|\,dz\,dn\le2l(P_i)\,𝔼_J\langle T_J'\rangle_1(P_i)\le2C'𝖭^{-\hat{𝖺}-1}l(P_i)\le2C'𝖭^{-\hat{𝖺}-1}(z_i-z_{i-1}).
```
The sum over $`i`$ is at most $`2C'𝖭^{-\hat{𝖺}-1}(|y-y'|+2\varepsilon)`$, because $`z_m-z_{m-1}\le2\varepsilon`$ by (2.1). By (2.2) the left side of (2.4) is at most $`𝔼_J\int_{n_0}^{n_0+1}\!\int_y^{y'}|T_J'|\,dz\,dn`$, hence at most this sum. The proof uses no averaging over the centres of the cells, no density and no strand. $`\square`$

### 5.3. The limit in 18.4 and in [B], Section 3, by strong convergence

By Mazur's lemma in a weighted direct sum over the rational $`y`$ there are finite convex combinations $`S_k=\sum_{j\ge k}\theta_{k,j}T^{\varepsilon_j}`$ such that, after passing to a subsequence, $`S_k(\cdot,y)\to T(\cdot,y)`$ in $`L^2(ℙ\otimes dt)`$ and almost everywhere, for all rational $`y`$ at once. The bound $`A_2`$ for the slope of $`f_\xi+T_\xi`$ passes to the limit pointwise (in the Gaussian case for $`|\xi|\le1/\varepsilon_k`$, and these sets exhaust $`ℝ^\nu`$). The functions
```math
g_k(\xi,t,w)=\sum_j\theta_{k,j}\int\varrho_{\varepsilon_j}(z)\,T^{\varepsilon_j}_\xi(t,Y_w^{\varepsilon_j}(t)+z)\,dz
```
satisfy $`|g_k-S_k(\xi,t,Y_w(t))|\le2\varepsilon_kA_\xi`$ (for decreasing $`\varepsilon_j`$), so $`g_k\to T_\xi(t,Y_w(t))`$ almost everywhere, for every $`w`$. By convexity and (18.1), $`𝔼\int\!\int_0^1|\partial_tg_k|^2dt\,d\mu\le C\rho_*\mu(𝒲)`$ on $`\{|Y_w(0)|\le𝗋_1\}`$ for large $`k`$, and by 18.3 $`g_k`$ is bounded in $`L^2`$ there, so it converges weakly in $`L^2`$, too. Hence $`t\mapsto T_\xi(t,Y_w(t))`$ has a weak derivative $`\omega`$ with $`\|\omega\|^2\le C\rho_*\mu(𝒲)`$. In the same way (2.4) gives $`𝔼_J|S_k(t,y)-S_k(t,y')|\le C'𝖭^{-\hat{𝖺}-1}(|y-y'|+2\varepsilon_k)`$ for every $`t`$, hence (V2) for almost every $`t`$, and then for every $`t`$ by continuity. $`\square`$

### 5.4. 18.5 without the essential infimum

Add the auxiliary strands of [B] to the flow; this costs a factor 2 in the mass. Fix $`\xi`$ outside a null set. For almost every $`y`$ the function $`\tilde T_\xi(\cdot,y)`$ belonging to $`Y\equiv y`$ is absolutely continuous. For two such $`y,y'`$ the inequality with $`A_2`$ holds for almost all $`t`$, hence for all $`t`$. So $`y\mapsto f_\xi(t,y)+\tilde T_\xi(t,y)`$ extends for *every* $`t`$ to an $`A_2`$-Lipschitz function $`U_\xi(t,\cdot)`$, and $`U_\xi`$ is continuous in $`(t,y)`$. For almost every $`t`$ it equals $`f_\xi+T_\xi`$. For almost every strand $`w`$ the functions $`U_\xi(t,Y_w(t))`$ and $`f_\xi(t,Y_w(t))+\tilde T_\xi(t,w)`$ agree for almost all $`t`$, and both are continuous, so they agree for all $`t`$. This is (18.2), without supports of measures and without McShane's formula. (Measurability: $`U_\xi(t,y)`$ is the limit of the means of $`f_\xi+T_\xi`$ over small squares at $`(t,y)`$.) $`\square`$

## 6. Attempts to break the statements

*By hand.* None of the following contradicts a statement.
- One strand: $`U_\xi(t,y)=\langle\xi,f(t,Y(t))\rangle`$ has no error at all.
- Two strands that cross: $`T=U-\langle\xi,f\rangle`$ has the same value on both at the crossing, so one cannot use two independent constants. But $`T`$ has to change along a strand only where the slope of $`\langle\xi,f\rangle`$ between the strands exceeds $`A`$, and this is rare.
- Static strands at every $`y`$ together with strands of velocity $`\pm1`$: then $`\partial_tT`$ and $`T'`$ must both be small in the mean. (17.1) gives both.
- The balls of Remark 2 in [B]: the powers of $`𝖭`$ are consistent with $`A=C(1+C_1(3𝖺+1))`$.

*Numerically (double precision; this illustrates the statements and proves nothing).*
- **The complete law with crossing moving strands** (5 bumps, light background, $`ℝ^3`$-valued data, $`|\hat p|`$ far above $`A`$). For $`A=1`$, $`\max|\hat p|=5.3`$ both sides of (16.2) are $`0.2932089`$ ($`0.2104727+0.0827362`$ on the left). The defect is $`-3\cdot10^{-8}`$, $`-1.3\cdot10^{-9}`$, $`-2\cdot10^{-10}`$ for 96, 160, 256 points. Lemma 17: $`\iint W|𝗏'|^2=0.0614764`$ against $`\int\lambda_0𝗏_0^2-\int\lambda_S𝗏_S^2=0.0614771`$.
- **Gaussian means for the moving law** (Proposition 23; $`\xi`$ standard Gaussian in $`ℝ^6`$, $`|𝐟'|=1`$, two flows, 32 samples for each; $`\kappa=0.1`$, $`K_1=20`$). For $`A=0.5,\,0.75,\,1,\,1.5,\,2`$ the mean of $`\int\lambda|𝖣_tT|^2(n_0)\,dy/\Lambda`$ is $`4\cdot10^{-2}`$, $`1.0\cdot10^{-2}`$, $`2.5\cdot10^{-3}`$, $`9\cdot10^{-5}`$, $`3\cdot10^{-7}`$ for the first flow and $`5\cdot10^{-2}`$, $`1.4\cdot10^{-2}`$, $`5.2\cdot10^{-3}`$, $`1.8\cdot10^{-4}`$, $`2\cdot10^{-7}`$ for the second one. The mean of $`\int_{n_0}^{n_0+1}\!\int\lambda|T'|^2/\Lambda`$ is at most $`1.6`$ times as large. The statistical errors are 25 to 100 per cent.
- **Theorem M(b) by quadratic programs**: the least possible $`\int\!\int|\frac d{dt}T(t,Y_w)|^2`$ under the lateral constraint $`A`$, for trees of strands that cross on all scales, fans through one point, Cantor sets and random crossing paths, with up to 128 strands and 11 scales. For the tree with 64 strands the means are $`1.1\cdot10^{-2}`$, $`2.4\cdot10^{-3}`$, $`4.6\cdot10^{-4}`$, $`6.9\cdot10^{-5}`$, $`7.3\cdot10^{-6}`$ for $`A=1,1.5,2,2.5,3`$. There is a fast decay in $`A`$, and no growth beyond the statistical error from depth 5 to depth 6.
- **Places far from all strands** (two heavy strands, density ratio $`10^4`$ and $`10^5`$, 60 samples). The mean of $`|T'|`$ in the gap is of the same size as on the strands, and it decays in $`A`$ in the same way. For ratio $`10^4`$ (strands/gap): $`0.030/0.031`$ for $`A=1`$, $`0.0020/0.0045`$ for $`A=1.5`$, $`0.0003/0.0008`$ for $`A=2`$. This agrees with (13.5) and (2.4) at every place.

## 7. Limits of this audit

I did not referee Sections 1 to 12 of [V], nor [R] and [P] beyond the places needed for (g) and (h). I did not check the credits and the bibliography of [V]. The verdicts for Theorem M, the Corollary and Proposition B are therefore only as strong as Lemmas 1 to 3, 11, 13, Proposition 14 and Lemma 15.

**Programs** (in `checks/plane-uniform-moduli-audit-3`): `cas_identities.py`, `cas_mass_coordinates.py` (computer algebra), `moving_law.py`, `moving_gauss.py`, `qp_theoremM.py`, `far_places.py`, `check_13_2.py` (numerics), `out_*.txt` (their output).
