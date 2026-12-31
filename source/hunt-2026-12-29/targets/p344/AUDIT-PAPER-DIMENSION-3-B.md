*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the paper `papers/p344-lossless-decoupling-paraboloid-three-dimensions.tex`, on Sections 7 to 12 and Appendix A of its version before the corrections (sha256 `6609ed07af32a969...`). The corrections are carried out in the published version. No human has checked the paper or this report. sha256 of the original report: `e21d963125899b189fd0064ceb5957fd66480746da26e220aacd3daab7996797`.*

*Display version of 31 December 2026: the formulas are written in the form that GitHub shows without damage. The content is unchanged.*

# Audit B: Sections 7 to 12 and Appendix A of "Lossless ℓ<sup>2</sup> decoupling for the paraboloid in three dimensions"

*30 December 2026. Written by an AI agent. No human has checked this report.*

*Object:* `p344-lossless-decoupling-paraboloid-three-dimensions.tex`, sha256 `6609ed07af32a96939a5e6c4afd6e1ce39d80e4de2578260d3025dee03d37c09`, 63 pages. Line numbers (l.) refer to this file. As in the paper, $`q=p/2`$, $`K=K(\rho)`$ is the best constant in the restricted inequality (3.1), $`E`$ is the energy, and $`ℰ_0=E(F)+E(F')`$ in Section 7.

## 1. Verdict

**The paper as a whole: VALID.**

* I found no error in my part. No statement, exponent or constant has to be changed. The findings in Section 2 concern the wording only, and the proof does not need any of them.
* The verdict on the whole paper rests on my line-by-line check of Sections 7 to 12 and Appendix A, and on a reading of the rest. I also followed all proofs in Sections 3 to 6 and found no error there. I read Sections 1 and 2 and Appendix B less closely. For Sections 1 to 6 and Appendix B the two other reports have priority.
* The gains in Proposition 7.1 and Theorem 11.1 are true powers of $`\alpha`$ for every $`p\in(2,4)`$, uniformly in $`\rho`$. I found no hidden $`\log(1/\rho)`$, no circle in the choice of the constants, and no forbidden use of the maximal theorem.

| Statement | Line | Verdict | Constants depend on |
|---|---|---|---|
| Proposition 7.1 | 1203 | VALID | $`p,c_5,c'`$ |
| Lemma 7.2 | 1264 | VALID | $`p`$ (first $`\eta`$, then $`\alpha_0`$) |
| Lemma 7.3 | 1290 | VALID | $`p`$ |
| Lemma 8.1 | 1492 | VALID | $`\mu`$ is absolute, $`C`$ depends on $`C_7`$ |
| Theorem 9.1 | 1555 | VALID | $`C(A_1,M_1)=CA_1^2M_1^2`$ with $`C`$ absolute |
| Proposition 9.2 | 1570 | VALID | $`C`$ on $`p,C_{10}`$; $`C_9`$ on $`p`$ |
| Lemma 10.1 | 1686 | VALID | $`p`$ |
| Lemma 10.2 | 1768 | VALID | $`p`$ |
| Theorem 11.1 | 1786 | VALID | $`p`$ |
| Remark 11.2 | 1941 | VALID (a heuristic remark, and it says so) | none |
| Section 12, proof of Theorem 3.8 | 1945 | VALID | $`C_\tau`$ on $`p,\tau`$ |
| Lemma A.1 | 2004 | VALID | none besides $`U_0`$ |
| Lemma A.2 | 2070 | VALID | absolute |
| Absorption at the end of the proof of Theorem A | 589–595 | VALID | $`p,L,A_0`$ |

Here "$`p`$" includes the parameters $`b_*,\kappa,\sigma,\varepsilon,\lambda`$ of Section 3.5 and $`N_2`$, which are functions of $`p`$. No constant depends on $`\rho`$, $`\Lambda`$, $`K`$, the number of caps, the functions or $`\alpha`$.

## 2. Findings

All findings concern wording. The corrections W1 to W5 were delivered as a patch, which has been applied.

| No. | Place | What | How serious | Correction |
|---|---|---|---|---|
| W1 | l. 1551, after Lemma 8.1 | "The lemma is the only place where all three directions are used." This is not accurate. Section 7 also works in three directions: $`e_i,e_k`$ come from the two waves and $`e_j`$ from the lightness. | Minor, no effect on the proof | "… where the transversality of all three waves is used." |
| W2 | l. 1490, Section 8 | "any number in $`(0,\frac12)`$ would do" is true, but $`\mu`$ then depends on that number. The proof needs $`\mu`$ small against $`\frac12-a_*`$. The Gaussians in Section 9 below show that this is necessary for functions of which one knows only (8.2). | Clarity | One clause |
| W3 | l. 1903, Case II | Lemma 10.2 is used in all of $`2B_l`$ at the scale $`r_l`$, although the points there can have other stopping times. This is correct, because the lemma holds for all $`r\in𝒮`$. A reader will stop here. | Clarity | One sentence |
| W4 | l. 1429, Section 7.4 | It is not said that the smallest $`t`$ exists and that $`T(x)`$ is measurable. Both follow from continuity in $`(t,x)`$. The proof needs neither minimality nor measurability. | Clarity | One sentence |
| W5 | l. 1899 | The numbers $`K_1,K_2,K_3`$ stand next to the constant $`K`$, for instance in (11.9) and (11.10). | Optional | One clause |
| W6 | l. 1204 | Proposition 7.1 assumes $`i\in\{1,3\}`$. The proof does not use it. | Harmless | None needed |

## 3. The five parts that differ from the audited text

**3.1 Proposition 9.2.** The normal of the plate is now $`𝐧_n=e_i+2\beta_ig_n`$ with the label $`g_n`$ of an arbitrary cap of $`F_n`$.

* The proof uses only $`|𝐧_n-e_i|\le4\kappa`$ and $`|g-g_n|\le\lambda s+\sqrt3\,r_-\le2r_-`$. Both hold for every cap. With the centre of the cube, as in the old text, $`𝐧_n`$ need not be close to $`e_i`$ for $`r_-\in\{\frac12,1\}`$.
* The plate, the norm $`|y|_n`$ and the cutoffs contain $`\beta_i`$ in the same way, so it cancels.
* First claim: the tail of $`w_n`$ gives $`\Lambda_1^{-17/4}\le\Lambda_1^{-1}`$. In (b) and (a) the powers of $`m_n`$ cancel: $`T_n^{2-p}m_n^{q-1}=\alpha^{-(1-c_{\rm cut})(p-2)}`$ and $`T_n^{4-p}m_n^{q-1}=\alpha^{(1-c_{\rm cut})(4-p)}m_n`$.
* In (a) the points $`b_n`$ have bounded multiplicity, because the cubes $`𝒬_n`$ are different and $`\|ℒ\|\le C`$.
* $`C_{10}=2c'+13`$ is large enough. Lemma 10.1 gives $`N\le C\alpha^{2c'+10}\le\alpha^{C_{10}}`$, and $`N`$ enters only through $`1+\log N\le C\log\alpha`$.

**3.2 Section 11.3 (Case II).** The shorter proof is correct.

* (11.10) holds in every class. If $`K_i\ge\frac14\alpha^{c_5}`$, it follows from (11.9), because $`qc_3<c_5`$. Otherwise the term $`\alpha^{2-c_5}`$ is at most half of $`\alpha^2/K_{i,l}`$, and the weak type $`(1,1)`$ inequality is applied to $`V_{b,i}`$, one block at a time. There are at most $`C\alpha^{2\varepsilon_2}`$ blocks, and $`c_{\rm cut}(p-2)+2\varepsilon_2=qc_{\rm cut}`$ exactly.
* The weights $`\frac7{16},\frac18,\frac7{16}`$ leave the exponents $`-(a_*-\frac7{16})=-\frac{255}{4096}`$ for $`K_1,K_3`$ and $`-(a_*-\frac q8)<-\frac{1023}{4096}`$ for $`K_2`$. All are negative. So it is enough that all $`K_i\ge c\alpha^{-2c_0}`$ and that one $`K_i\ge\frac12\alpha^{c_3}`$.
* The total exponent beyond $`-p`$ is $`4c_0+\frac78qc_{\rm cut}-\frac{255}{4096}c_3\le-\frac{225}{4096}c_3\le-\frac1{20}c_3`$. This beats the $`C(\log\alpha)^3`$ classes.
* (10.3) contains everything that Lemma 10.2 needs. By the definitions $`c_{\rm cut}(4-p)=4\varepsilon_2`$ and $`\varepsilon_2(q-1)=16c_0`$. The exponent $`c_4`$ of the old text is not missing anywhere.

**3.3 Lemma 10.1 and Section 10.4.**

* Lemma 10.1: there are at most $`𝔟_\alpha^{-2}=\alpha^{2c'+10}`$ intersections of slabs. In each one the difference $`x`$ of two labels satisfies $`|x|\le2C_Sr+\frac14|x|`$. For $`r>r_0`$ there are at most $`C\alpha^3`$ cubes.
* At a side event the mass $`M`$ is at least halved, so each cap has at most $`C\log\alpha`$ proper side events.
* If a cap of $`\Theta_i^{\rm dh}(r_-)`$ has its label in $`Q`$ but not in $`Q^\circ`$, it has a side event inside the block. If this event is not proper, the cap lies in $`\mathrm{Ti}_{i,b}`$, whose mass is at most $`C\alpha^{2c'+10-C_{10}}=C\alpha^{-3}`$.
* The decomposition (10.6) is exact for every $`r\in b`$, also for $`r>r_0`$.

**3.4 Proposition 7.1.** The set is measurable for the reason given in l. 1210. For $`T(x)`$ see W4. The sets whose measure is estimated are $`𝒩`$, $`𝒵`$, $`𝒳'`$ and $`\{x\in𝒳'\cap5B_l:T(x)\le4T_l\}`$. The last one lies in the measurable set $`\{ℳ(u𝟏_{V_l})\ge c\varpi\}`$.

**3.5 Appendix A.** Everything is correct with the constant $`CA_1^2M_1^2`$.

* *Hilbert space:* for complex Gaussian variables $`𝐄|\sum_m\gamma_m\langle v,h_m\rangle|^4=2|v|^4`$. The factor 2 appears on both sides, and Minkowski's inequality in $`L^2(d𝐏)`$ gives the right order of the sum and the expectation.
* *Weights:* $`2w\le\pi_i\pi_j+\pi_k\pi_l`$, and $`𝒢'`$ is invariant under $`(i,j)\leftrightarrow(k,l)`$. So $`\sum_{𝒢}w\le CM^2(2+2V)`$ needs no factor $`A`$.
* *Other sum:* only here $`|d|`$ is exchanged with $`|d'|`$, and $`1+|d|\le3A(1+|d'|)`$ gives the second factor $`A`$.
* *Lemma A.2:* for $`r>4A`$ the bounds $`|h|\ge\frac D2`$ and $`|v|\ge3A`$ hold, so $`\|S_v+S_d\|\le CA/D`$.
* I derived again the formula for $`𝖣w`$, both representations of $`G_{ijkl}`$, the identity (A.4), the count (A.8) and the maximum principle in Lemma A.1.

## 4. The special questions

### (a) Section 7

The gain is $`\alpha^{-c_b}`$ with $`c_b=\frac{4-p}{12800}`$, for all $`2<p<4`$ and uniformly in $`\rho`$. The terms of Lemma 7.3 are as follows ($`\nu=\alpha^{-c_\nu}`$, $`\varkappa=\nu^{-10}`$, $`\alpha^{-(2-q)}=\nu^{100}`$).

| Step | Part | Bound | Source of the gain |
|---|---|---|---|
| 0 | the time $`t_*`$; the term $`\mu_1^2s^2\Pi`$ | $`C\nu^{100}ℰ_0`$; $`C\alpha^{-1/2}Kℰ_0`$ | (7.5); $`\mu_1\le C\alpha^{-1/2}`$ |
| 1 | $`\min(𝖺,𝖻)\le\nu S`$ | $`C\nu^{1/4}Kℰ_0`$ (the largest term) | Lemma 4.1(ii) |
| 2 | atypical points | $`C\nu Kℰ_0`$ | Lemma 4.1(iii), $`q>1`$ |
| 5 | low frequencies | $`C\nu^{77}(\log\alpha)^Cℰ_0`$ | second bound in (7.7) |
| 6 | generic part | $`C\nu^{10q-4}Kℰ_0`$ | the stretching $`\varkappa`$ |
| 7 | light part | $`C\nu Kℰ_0`$ | $`𝔟^{(q-1)/2}`$, Lemma 6.1 |

* *Lemma 7.2:* in the directions $`𝐧_i`$ and $`𝐧_k`$ one of the two logarithmic derivatives is small by (7.3). In the direction $`e_j`$ only the minimum can be subtracted, and it is the main part of $`𝓔`$.
* *Disjoint balls:* Lemma 4.2 is applied with $`\Phi=\tilde\Pi`$. This function is smooth, and $`\int\tilde\Pi(t)\le\int(u+u')^q<\infty`$. I derived the lemma again; the constant is $`1+(\frac43)^{3/2}\le3`$.
* *Stage 1:* the exponent is $`-p+4c_5-\frac18c_\nu`$.
* *Stage 2:* the lower bound for $`u'`$ is moved over the distance $`\varkappa^2\sqrt T`$. This costs $`\varkappa^8\alpha^{1+c_\nu}=\alpha^{1+81c_\nu}\ll\varpi`$. The exponent is $`-p-\frac1{16}c_\nu+2qc_5`$, times $`(\log\alpha)^{3/2}`$. The exceptional set $`𝒩`$ gives $`-p-qc_\nu`$.
* *Sum over the scales $`R`$:* in Step 6 the time intervals $`(\frac14t_R,t_R)`$ are disjoint. In Step 7 Lemma 6.1 sums over the tree. The number of scales does not enter.

### (b) Section 8

Lemma 8.1 is correct. If one component $`X_m`$ vanishes, then $`𝔮\ge a_*(1-2a_*)\sum_iX_i^2`$, and this gives (8.3). First $`\eta`$ and then $`\mu`$ is chosen. The ends $`\varsigma\to0`$ and $`\varsigma\to t`$ are justified. The remark that $`a_*=\frac12`$ is possible if $`|G_i|^2`$ does not depend on $`x_i`$ is correct. The Gaussian tests are in Section 9 below.

### (c) Scales, constants, stopping time

* *Number of scales.* It never enters. There are at most $`C\alpha^{\varepsilon_1}`$ blocks of the first kind and $`C\alpha^{\varepsilon_2}\log\alpha`$ of the second kind. Suprema over a block use Lemma 4.3, whose constant does not depend on the number of sets. All logarithms are logarithms of $`\alpha`$.
* *Circle.* There is none, see Section 7.
* *Maximal theorem.* Every function inside a maximal operator is independent of the point: $`|F_i^\natural|^2`$, the supremum over a block of the changing parts, $`|F_Q|^2`$, $`V_{b,i}`$ for a fixed block, $`u`$, $`u'`$ and $`u𝟏_{V_l}`$ for a fixed ball. The stopping time only selects points, disjoint balls and blocks. In Case II the balls with $`b(l)=b`$ are treated together, and the sum over $`b`$ costs the number of blocks.

### (d) The factor K+1

It is used correctly. The summand 1 comes from Steps 0 and 5 of Lemma 7.3. In Section 12 it goes into $`C_\tau`$. The proof of Theorem A uses $`\tau=\frac14`$ in (3.12) and $`\tau_1=1/(4C_{1/4}+4)`$ in (3.13), and gets $`K\le C+\frac12K`$ for the same $`\rho`$, exponent $`p_0`$ and $`\Lambda`$. Since $`K<\infty`$ for each $`\rho`$, this gives $`K\le2C`$.

### (e) Attempts to break the statements

I found no counterexample, see Section 8.

## 5. Further points of the line-by-line check

These steps are not mentioned above. I recomputed them, and all are correct.

| Place | What I recomputed |
|---|---|
| 7.2 | The labels of $`F`$ have distance at most $`2\sqrt3\alpha^{-1}+\lambda s\le4\alpha^{-1}`$ from $`\bar g`$; $`\lvert\zeta^y\rvert^2\ge\frac23\lvert\zeta\rvert^2`$; $`\mu_1\le C\alpha^{10c_\nu-1}`$ |
| 7.3, Step 2 | The case $`m=1`$: $`x^q\log\frac8{\nu x}`$ is increasing on $`(0,\nu)`$. The sum over $`m`$ with the factor $`m^2`$ converges |
| 7.3, Step 3 | (7.8)–(7.11). In (7.9) the decay $`2^{-10(m-1)}`$ beats $`2^{3m+m/10}`$ |
| 7.3, Step 4 | $`2\kappa'+4\kappa\le(\frac1{16}+\frac1{15})\kappa_*<\frac17\kappa_*`$. The distance to $`\pm e_j`$ is then below $`\frac14\kappa_*`$. The fourth part $`\eta_{\rm no}`$ never meets the spectrum |
| 7.3, Step 6 | The kernels for $`t<t_R`$ and $`t\ge t_R`$; Jensen's inequality for $`X^{q-2}v^2`$; the weights in the sum over $`R`$ |
| 11.1 | The tail in (4.2) is at most $`C\alpha^{2-\frac{13}2c_0}`$, so $`P_{t_0}\lvert F_i\rvert^2(x)\ge c\alpha^{2-\frac72c_0}`$. Also $`t(x)<\frac14s^{-2}`$, so $`r(x)\in𝒮`$ |
| 11.2 | Exponents of the exceptional sets: $`-p+qc_5-\varepsilon_1(q-1)`$ and $`-p+c_5-c_6(q-1)+\varepsilon_1`$. Both are below $`-p-4c_1`$ |
| 11.2 | $`8^{k_1}\le C\alpha^{c_5/2}`$ by (11.1). The lightness of $`\bar F`$ is at most $`2\alpha^{-c'-1}\le\alpha^{-c'}`$. The end is $`-p-c_b+2(c_5+c_6)+\varepsilon_1<-p-4c_1`$ |
| Lemma 10.2 | $`-p+4c_0-c_{\rm cut}(4-p)+\varepsilon_2`$, $`-p+pc_0-\varepsilon_2(q-1)`$ and $`-p+pc_0-2(q-1)+\varepsilon_2`$ are all below $`-p-4c_1`$; the loss is $`(\log\alpha)^2`$ |
| Section 12 | The three sets; the factors $`\alpha_1^{-pc_0/3}`$ and $`\alpha_1^{-c_1}`$; the sum over $`\alpha=2^\nu\alpha_1`$ |

## 6. Two second derivations

### 6.1 The end of Case II as a linear programme

This does not use the weights $`\frac7{16},\frac18,\frac7{16}`$. Fix a class, write $`K_i=\alpha^{k_i}`$ and $`\sum_l|B_l|=\alpha^{-p+\beta}KE`$, and put $`a=a_*`$, $`\delta=qc_{\rm cut}`$. Up to constants (11.9), (11.10) and the size of the $`K_i`$ say
```math
\beta\le qk_2,\qquad\beta\le k_1+\delta,\qquad\beta\le k_3+\delta,\qquad k_i\ge-2c_0,\qquad\max_ik_i\ge c_3 .
```
By (11.8) the contribution of the class is $`\alpha^{-p+v}KE`$ with $`v=3c_0+\beta-a(k_1+k_2+k_3)`$. For fixed $`\beta`$ the $`k_i`$ should be as small as possible.

* *$`k_1\ge c_3`$ (or $`k_3\ge c_3`$).* For $`\beta\le c_3+\delta`$ the slope of $`v`$ in $`\beta`$ is at least $`1-a-\frac aq>0`$. After that it is $`1-2a-\frac aq=2^{-11}-\frac aq<0`$. So

  $`\displaystyle v\le3c_0+c_3\Bigl(2^{-11}-\frac aq\Bigr)+\delta\Bigl(1-\frac aq\Bigr)\le-0.24\,c_3 .`$
* *$`k_2\ge c_3`$.* The maximum is at $`\beta=qc_3`$, and $`v\le3c_0+c_3(2^{-11}q-a)+2a\delta\le-0.48\,c_3`$.

So Case II has a gain of at least $`0.24\,c_3`$, and the paper's $`\frac{225}{4096}c_3`$ is on the safe side. The sign of the main term only needs $`a>\frac q{2q+1}`$. An exact computation on a grid of $`p`$ confirms both formulas (`case2_lp.py`).

### 6.2 Proposition 7.1 with free parameters

Let $`\nu=\alpha^{-c}`$, $`\varkappa=\nu^{-A}`$, $`\nu_1=\nu^\theta`$ and $`𝔟\le\alpha^{-c'}`$, with $`c,A,\theta,c'`$ free.

*Why one direction is hard.* In each direction the heat flow of $`\psi(𝖺)\psi(𝖻)`$ gives the form $`\gamma(1-\gamma)X^2-2\gamma\gamma'XY+\gamma'(1-\gamma')Y^2`$. Its determinant is $`\gamma\gamma'(1-\gamma-\gamma')`$, and $`\gamma+\gamma'\ge q>1`$. So the form is indefinite for every $`p>2`$, and a good sign needs that $`X`$ or $`Y`$ is small. This holds along $`𝐧_i`$ and $`𝐧_k`$. Along $`e_j`$ the error $`\Pi\min(X_j^2,Y_j^2)`$ remains.

*The error.* Where $`\min(𝖺,𝖻)\le\nu S`$ it costs $`\nu^{1/4}K`$, and at atypical points $`\nu^q\log\frac1\nu\,K`$. Elsewhere it is at most $`\nu^{-2}S^{q-2}|\partial_j𝖺|^2`$, and the change of the weight to another scale costs $`\nu^{-1}`$. Split $`\partial_j𝖺`$ by its frequency $`\zeta`$ with $`|\zeta|\sim R`$:

* *low, $`|\zeta|\lesssim s`$:* $`\alpha^{-(2-q)}\nu^{-3}\varkappa^2`$ up to logarithms. This is at most $`\nu`$ if $`(4+2A)c<2-q`$.
* *generic, $`|𝐧_k\cdot\zeta|\gtrsim|\zeta|`$:* the stretched flow removes these frequencies after the time $`(\varkappa R)^{-2}`$ instead of $`R^{-2}`$. This gives $`\varkappa^{-2}`$, the weight costs $`\varkappa^{2-q}`$ and typical points cost $`\varkappa^{1/10}`$. The product with $`\nu^{-3}`$ is at most $`\nu`$ if $`A(q-\frac1{10})\ge4`$.
* *light, $`\zeta`$ near the axis of $`e_j`$:* $`\nu^{-3}\varkappa^{2-q}𝔟^{(q-1)/2}`$. This is at most $`\nu`$ if $`\frac12c'(q-1)\ge(4+A(2-q))c`$.
* *$`|𝐧_i\cdot\zeta|\gtrsim|\zeta|`$:* does not occur, by (7.12).

*The two stages.* Stage 1 gains $`(\frac14-2\theta)c-4c_5`$. Stage 2 needs $`(8A+1)c+2c_5<1`$ and gains $`\theta c-2qc_5`$ up to $`(\log\alpha)^{3/2}`$. The set $`𝒩`$ gains $`qc`$.

The paper takes $`A=10`$, $`c=\frac{2-q}{100}`$, $`\theta=\frac1{16}`$ and $`c'\ge\frac{28c}{q-1}`$. All conditions hold for $`2<p<4`$ (`sec7_free.py`). With $`c_5\le2^{-8}c`$ the smallest gain is at least $`\frac3{64}c`$ up to logarithms, so $`c_b=\frac1{64}c`$ is safe. Of these conditions only the one for the low part needs $`p<4`$, and none contains $`\rho`$.

## 7. Order of the constants, and what is used from Sections 3 to 6

The order is: exponents of Section 10.1 and $`N_2`$ (from $`p`$); $`b_*(p)`$; $`C_S,\kappa_*`$ (from $`b_*`$); the absolute constants $`c_\mu,C_w,\mu`$; $`\kappa`$; $`\sigma(p,\kappa)`$; $`c_B,\delta,L_0,L_1`$; $`\varepsilon,\lambda`$; the constants of Sections 7 to 11; $`\alpha_0`$; for given $`\tau`$ the number $`\alpha_1`$; at the end $`\Lambda`$.

There are two forward references, and neither is a circle.

* $`\mu`$ is chosen in Section 8 and used in (3.14) and Section 4.5. The proof of Lemma 8.1 uses only (8.2), so $`\mu`$ does not depend on $`\kappa`$. It also does not depend on $`C_7`$, which enters only the final constant $`e^{6C_7C_8}`$. This matters, because $`C_7\ge\max(C_w^2,C_{14}^2)`$ is chosen after $`\kappa`$.
* $`N_2`$ is chosen in (11.1) and used from Section 4.1 on. The condition contains only $`c_5`$ and $`c_6`$.

| Used statement | Where | Hypotheses |
|---|---|---|
| Lemma 3.4, inequality (3.9) | (7.2), (9.1), Lemma 10.2, Sections 11 and 12 | only for waves: $`U,U'`$, enriched waves, partial sums, multiples |
| Lemma 3.9(a), (b), (3.15) | Lemma 10.1; Proposition 9.2 | $`i\in\{1,3\}`$; $`\lvert g\rvert\le2\kappa`$ on the spectra |
| Definition 3.10 | (10.4), Case I | passes to subsets; factors 2 (enriched) and $`1/m_Q`$ (normalised) are counted |
| (H1)–(H4), (4.1), (4.2) | Sections 7 and 11 | in Section 7 also in the coordinates $`y`$; both sides have the same Jacobian |
| Lemma 4.1(ii), (iii), (iv) | Lemma 7.3 | (iii) with $`k=2m`$ |
| Lemma 4.2 | Stage 1 | radii are powers of 2, $`\tau_l=8𝗋_l^2\in[r_+^{-2},t_*]`$ |
| Lemma 4.3 | (10.5), Lemma 10.2 | the families are monotone in $`r`$, or differences of two such families |
| Section 4.5, Lemma 4.4 | Sections 8 and 11 | Cases 1 and 3; Proposition 9.2(c) gives Case 2 because $`C_{14}\ge8C_9`$ and $`2\kappa\le\frac\mu8`$ |
| Lemma 4.5 | Case I ($`R=r_0`$), Case II ($`R=r_+`$) | $`t^{-1/2}\le R`$; distances at most $`\lambda s`$ and $`\frac18r_-`$, both at most $`\frac R4`$ |
| Lemma 4.6(a), (b) | Sections 7 and 11.1 | (b) in the general form, since $`\lvert\zeta^y\rvert^2\ge\frac23\lvert\zeta\rvert^2`$ |
| Section 5.1 | Section 7 | $`4\alpha^{-1}=c_\mu\mu'`$ and $`\mu'<1`$ |
| Lemma 6.1 | Step 7 | $`\Sigma_R=C_6\varkappa\tilde S(R^{-2})\ge W_R*u`$ by (7.11) |

All statements are used as they are proved there.

## 8. Attempts to break the statements

* *Lattice.* Let $`F=N^{-1}\sum_{k\in[0,N)^2}e(k\cdot x+|k|^2t)`$, so the mass is 1. For $`N=8,\dots,64`$ and $`1\le\alpha\le N/\sqrt2`$ the number $`\alpha^4|\{|F|>\alpha\}|`$ lies between 0.31 and 0.58, and $`\|F\|_4^4`$ grows by about 1 when $`N`$ is doubled. So the level sets have measure about $`\alpha^{-4}E`$. This agrees with Theorem 11.1, whose gain $`c_1`$ is much smaller than $`4-p`$.
* *$`p`$ close to 4.* All exponents contain the factor $`4-p`$ and tend to 0, so the constants blow up. This agrees with Proposition E. At $`p=4`$ the proof has no gain, as it must be.
* *All caps in a thin slab.* These caps have a finite number $`r_{ij}(\theta)`$. They are then either light in the other direction (Case I) or doubly heavy. Doubly heavy caps lie in few cubes.
* *Few cubes.* The main part follows the cubes $`Q^\circ`$. For a single cube the part with $`|F|\le\alpha^{1-c_{\rm cut}}`$ is excluded already by $`|F|\ge\alpha^{1-c_0}`$, since $`c_0<c_{\rm cut}`$.
* *Exactly light model for Proposition 7.1.* Let $`u=u(x_j,x_k)`$ and $`u'=u'(x_i,x_j)`$, and let the mean of $`u`$ over every line in the direction $`e_k`$ be bounded. (This is the case if $`u`$ has no frequency on the axis of $`e_j`$ except 0.) At one fixed scale slicing gives a gain of about $`\alpha^{-2}`$. For many scales slicing would lose the number of scales. Lemma 4.2 avoids this loss.

## 9. Computations (evidence, not proof)

| File in `checks-dimension-3/paper-audit-b` | What | Result |
|---|---|---|
| `exponents.py`, `sec7_free.py`, `case2_lp.py` | conditions (7.1), (10.1)–(10.3) and Section 6 of this report, exact rational arithmetic for about 400 values of $`p`$ | all hold |
| `forms_72_81.py` | smallest eigenvalue of the forms behind Lemmas 7.2 and 8.1 at random points | positive for small $`\eta,\mu`$. Without $`\min(X_j^2,Y_j^2)`$ Lemma 7.2 fails ($`-0.40`$ to $`-0.93`$). For $`a_*`$ and $`\mu=\eta=10^{-3}`$ the form of Lemma 8.1 is not positive ($`-3\cdot10^{-3}`$) |
| `lemma81_gauss.py`, `lemma81_gauss2.py`, `gauss_explicit.py` | Lemma 8.1 for $`v_i=e^{-\langle A_ix,x\rangle}`$ with $`A_i(e_i-\mu c_i)=0`$, $`\lvert c_i\rvert\le2`$ | for thin tubes the ratio of the two sides is bounded in $`x`$ only if $`\mu\le(\frac1a-2)/(4\sqrt2)`$ to first order; for $`a_*`$ this is $`1.7\cdot10^{-4}`$. The sign change was seen between 0.9 and 1.1 times this number. Below it no violation was found |
| `lemma81_tubes.py` | random sums of tubes | largest ratio 1.0, 1.11, 1.57, 2.80 for $`\mu=0,\ 0.02,\ 0.1,\ 0.3`$ |
| `appA_check.py`, `appA_check2.py` | formula for $`𝖣\Phi`$, (A.6), Lemma A.2 for random systems | all hold |
| `section10_sim.py` | the whole construction of Section 10 for 24 random systems of labels (lattice, Cantor set, line, mixed) | all claims hold; at most 6 blocks of the first and 9 of the second kind, far below the bounds |
| `lattice_levels.py` | level sets in Section 8 | see there |

## 10. Readability, strength of the statements, citations

* An expert can follow my part at the first reading. The hardest passages are the proof of Lemma 7.3 and Section 10.4. An overview of the terms at the beginning of the proof of Lemma 7.3, such as the table in Section 4(a), would help. This is optional.
* Besides W1 I found no sentence that is stronger than what is proved. This includes the description of my part in Sections 1.4 to 1.6.
* I found nothing superfluous. The remark after Proposition 9.2 and Remark 11.2 are helpful and correct. In Remark 11.2 the condition $`\frac h2+\frac{3-h}{2q}>1`$ gives $`p<3`$ for $`h=0`$, $`p<4`$ for $`h=1`$, and always holds for $`h=2`$.
* Citations read at the source and found correct: Lai and Xu, arXiv:2612.26385v1 (16 December 2026), Theorem 1.2 and Sections 2 to 4, with the constant $`2080A^2M^2`$ and discs of radius $`64A`$; Bennett, Carbery and Tao, arXiv:math/0509262v1, Sections 3 and 4; Tao, arXiv:1907.11342v2, Theorem 1.12.

## 11. Comparison with the earlier audits

I wrote down my opinion on every section at 13:07 UTC. I opened `NOTE-DIMENSION-3.md` and the three audit reports only after that, at 13:12 UTC.

* All findings of the earlier audits that concern my part are taken into account in the new paper: the direction of the plate, the superfluous factor $`A`$ in Appendix A, the credits for the $`L^4`$ theorem and for the heat flow method, and the remark that partial sums and enriched functions are waves of the same system.
* The new proof of Case II is the shorter version from the second audit. My derivation in Section 6.1 is independent of its weights and confirms it.
* I found no disagreement with these reports.

## 12. Limits of this report

* I read my part completely six times, all on 30 December 2026. An AI agent can overlook an error that looks natural. A check by a human expert is still needed.
* I took Propositions 3.1 and 3.7 (with Appendix B) for granted after a reading. The other two reports cover them.
* The numerical tests cannot see gains as small as $`\alpha^{-c_1}`$. They only exclude gross errors.
* I did not compare the paper with the literature beyond the three sources in Section 10. In particular I did not check the remark on Lewko's theorem in Section 1.6.
* The platform did not stop any step.
