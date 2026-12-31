*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the paper or the notes from which it is composed; the same agent had written `AUDIT-PLANE-UNIFORM-MODULI-3.md` and `AUDIT-DUNFORD-PETTIS-PLANE-2.md` before. No human has checked the paper or this report. The object is the paper `papers/p035-dunford-pettis-lipschitz-functions-plane.tex` in the version before the corrections (80 pages, sha256 of the .tex `fbd054f5b5cee64ff3150e340f5db1113bb71ee4d309db4d84dee1c25b77b60f`); line numbers refer to that version. The three findings are carried out in the published version; F1, a misprint, also in `NOTE-DUNFORD-PETTIS-PLANE-2.md`. The programs are in `checks/paper-dunford-pettis-plane-2/`. sha256 of the original report: `cb63d35a959d0965f3a45c4ebb4aaaf6992c0499018d01188bb74b63237aa6c5`.*

# Audit of the main text, Sections S and 1 to 7, of "The Dunford–Pettis property of the space of Lipschitz functions on the plane"

31 December 2026. The auditor is an AI agent that had no part in writing the texts. No human has checked this report. In two earlier audits I had audited parts of Appendices V, B and G, and with Appendix G also its use in the main text (S.0, 4.2, (n4), (2.5)). For these places I am not a new reader.

**Object.** The paper in the version before the corrections (80 pages), sha256 of the .tex `fbd054f5b5cee64ff3150e340f5db1113bb71ee4d309db4d84dee1c25b77b60f` (checked). Line numbers refer to this file.

**My part.** Sections S and 1 to 7 (lines 165–787), line by line. The statements of the appendices are taken as given. At every place where one is used, I compared the quotation with what is proved there and checked its hypotheses. I also read Sections 0 and 8 and Appendices R and P.

**Method.** Several complete readings with every estimate derived again by hand, own tests, and three second derivations. My verdicts were fixed in writing before I opened any earlier report on these sections.

Notation as in the paper; $`C,c`$ are absolute constants.

## 1. Verdict

**VALID. Given the appendices, the main text proves Theorem Q′. I found no gap, no wrong statement, no constant that is used before it is chosen, and no sentence that claims more than is proved.** The findings are one misprint in a formula and two optional additions (Section 2).

| Statement (line) | Verdict | Constants depend on | What decides it |
|---|---|---|---|
| 1.1, (1.0) (167) | VALID | – | Local reflexivity for $`ℱ(ℝ^2)`$, then approximation: finitely many conditions. (0.2) concerns only the $`f_i`$. $`\lVert y^J\rVert\le2\varepsilon_0`$ also with labels switched off, because (1.0) holds for all $`K`$ |
| 1.2, (1.1), (1.2) (183) | VALID | absolute | Cycles have weighted length $`\le\frac32`$; total length $`\le\frac32+3\varepsilon'\le\frac{15}8`$ |
| 1.3, (1.3) (191) | VALID | – | $`F_z`$ is a left-continuous step function, so $`F_z(r^*)\ge\varkappa`$, and $`F_z<\varkappa`$ to the right of $`r^*`$ |
| Lemma 1.1 (197) | VALID | only the factor $`1/\varkappa`$ | $`c_kℙ(i_k=i)`$ stands on both sides and cancels |
| Proposition 1.2 (209) | VALID | $`\varepsilon',\varepsilon_0,\varkappa,\beta_0`$ on $`A_0,\delta`$ | The errors add up to $`0.0697\,\delta<\frac\delta4`$ |
| 1.4, parameters (223–259) | VALID | see Section 4 | No circle |
| S.0, (S.1)–(S.4) (265–305) | VALID | $`\varepsilon_*=C\bar\eta^2`$ | See Section 3; (W2) for $`J\setminus k`$ is (W2) under $`i_k=0`$ |
| Lemma S0 (333) | VALID | $`C`$ absolute | Maximal function; intervals $`\le\frac54\Delta`$; $`𝔼g^{𝖿}\le2\sum\eta_k`$. One misprint (F1) |
| (S.5), Lemma S1 (347–359) | VALID | $`4\nu_3/\nu_2^2`$, no $`q`$ | Orthogonality; second proof in 6.C |
| (S.6) (369) | VALID | – | Finitely many $`J`$, affine strands |
| Lemma S2 (373) | VALID | $`C`$ absolute, not on $`\theta_0,\lvert I\rvert`$ | $`\frac2{19}\le\frac18`$; $`4\cdot25^2=2500`$ indices; $`\frac73\le3`$ |
| (S.7), Lemma S3 (377–404) | VALID | $`C(\bar A+1)`$ | $`𝖣_J=U_J-U_{J\setminus k}-f_{k,i}`$ is $`(2\bar A+1)`$-Lipschitz in $`y`$; second proof of (b) in 6.A |
| Kept points, measurability (408–415) | VALID | – | Closed conditions in $`(t,D)`$ |
| (S1) (310, 417) | VALID | $`C_*`$ absolute | $`4\nu_3/\nu_2^2+3\nu_3+C(\nu_2+2\nu_3)`$ |
| Lemma S4, (S2) (312, 421–429) | VALID | $`\hat A=C_*(\bar A+1)`$ | "Not near" forces the same exceptional label for $`p'`$ |
| (S3) (316, 431) | VALID | slope $`\eta_S+3\theta_0C(\bar A+1)`$ | The number $`q+1`$ of the sets does not enter later |
| (S.9), (S4) (318, 437–440) | VALID | $`C_*`$ absolute | $`(\frac15+\frac25)\eta\ell`$ |
| (S5), (S.10), measurability (320, 442–475) | VALID | $`C_*,c,c_1`$ absolute | $`78b\le100b`$; A2: $`8\rho,24\rho,26\rho`$; A3: $`2\rho_p,6\rho_p,18\rho_p`$; B: points within $`5d_*`$ |
| **Theorem S** (308) | **VALID** | absolute | |
| S.6, remarks 1–3 (477–483) | VALID | – | |
| 2.1, Lemma 2.1 (489–497) | VALID | $`C_0(\varepsilon',\theta_0,K_A,\tau,\beta)`$, $`K_0(C_0,K_A,\beta_1)`$, $`h_0`$ on the system | $`h_0`$ is chosen after $`V_0`$ |
| (2.1), $`𝒯`$, $`𝒫`$ (499–507) | VALID | $`C`$ absolute | $`\lambda(𝒯^c)\le3(\beta+\nu)`$ |
| (2.2) (509) | VALID | – | $`12\tau K_A\le\frac{\theta_0\varepsilon'\beta_5}{800}`$ |
| (2.3), Lemma 2.2 (511–522) | VALID | – | Slope $`\le\tan(\frac{21}{20}\theta_0)\le2\theta_0`$ |
| Lemma 2.3 (526) | VALID | $`C'=C/(\theta_0\varepsilon')`$ | $`\frac1\pi-\frac1{50}>\frac1{10}`$, so transversal pieces meet; at most three steps |
| (2.4), (2.5) (530–537) | VALID | $`C/\kappa`$ | Lemma G1 for discs |
| Lemma 3.1, $`D_j,\sigma_j,\delta_j`$ (541–558) | VALID | – | True for every $`B_j\subset F_j`$. The number of levels depends on the system, but no estimate uses it |
| 4.1, (4.1), (4.2) (562) | VALID | absolute | $`2.14\,\ell\le3\ell`$; two scales |
| 4.2, (4.3), (4.4), measurability (572–592) | VALID | – | See (c) in Section 5 |
| 4.3 (594) | VALID | – | The recursion $`B_{<j}\to F_j\to`$ laws $`\to B_j`$ is not circular |
| Lemma 4.1 (600) | VALID | $`CC_0`$ | Each $`(A,s')`$ is charged $`\le CC_0`$ times |
| Lemma 4.2 (604) | VALID | $`C'=CC_0/\varepsilon'`$ | Vitali in $`t`$, then Chebyshev in $`\omega`$ |
| 4.4, (4.5), (4.6) (608–618) | VALID | – | |
| (5.1) (629) | VALID | absolute | $`\frac{\delta_j}{120}\le\ell(Q')\le0.075\,\delta_j`$; $`0.6+2.4=3`$ |
| Lemma 5.1 (643) | VALID | $`32\theta+C\nu_4+\nu`$ | $`𝒪(p)`$ depends on $`𝒟_j'`$, admissibility of its points on $`𝒟_{j-1}`$ |
| Proposition 5.2 (649–695) | VALID | $`A_2=12\hat A+31`$ absolute | Bounds $`(2\hat A+4)R`$, $`6R`$, $`(12\hat A+30)R`$, $`3R`$, $`6R`$ in the five cases; second proof in 6.B |
| (6.1), $`m_0`$ (699–703) | VALID | $`m_0(C_0,K_0,\epsilon_2)`$ | |
| (6.2), Lemma 6.1 (705–750) | VALID | $`A_3=90\hat A+3`$ absolute | (α): $`3\hat A+3+4\kappa`$; (β): $`90\hat A+2`$; (6.4) needs $`K_0\epsilon\le\frac1{80}`$ |
| (6.5) (761) | VALID | $`4A_3`$ | $`D_{i+1}\le\frac12D_i`$ |
| Lemma 6.2 (763–769) | VALID | $`A_0=A_2+12A_3+2`$ absolute | |
| Section 7: (P1), (P2), (P3), conclusion (771–787) | VALID | items 1–7 of 1.4 | $`\omega`$ is fixed after taking the mean |
| **Theorem Q′** (133), given the appendices | **VALID** | $`𝜼,\varepsilon_0`$ on $`\delta`$ only | |
| Lemmas 0.1, 0.2, Theorem Q, Corollary Q (103–161) | VALID | $`\frac\delta2`$, $`\frac\delta{2\Gamma}`$, $`\frac\delta{M\Gamma^2}`$ | Read and checked, but the part of another auditor |
| **The paper as a whole**, as far as my part decides it | **VALID** | | |

## 2. Findings

No finding changes a statement, a constant or a proof.

* **F1. Line 343, proof of Lemma S0.** *Misprint, cosmetic.* The formula has $`\partial_t[f_{k',i_{k'}}(t,Y_w)]`$. *Correction:* $`\partial_t[f_{k',i_{k'}}(t,Y_w(t))]`$.
* **F2. Line 689, Proposition 5.2, Case II(a).** *Optional.* The number 30 is not explained. *Addition after the display:* "($`2\cdot5.1+4\cdot4.8=29.4`$; the other terms are small.)"
* **F3. Line 235, Section 1.4.** *Optional.* Some letters have two meanings in the main text: $`\pi_k(i)`$ and $`\pi_i(\sigma)`$; $`\lambda_A`$ and $`\lambda`$; $`\omega_{J,z}`$ and $`\omega`$; the edges $`\tau`$ in 1.2 and the parameter $`\tau`$. The context always decides, but one sentence would help. *Addition:* "Some letters have two meanings, which the arguments or indices separate: $`\pi_k(i)`$ is the probability of a label, $`\pi_i(\sigma)`$ the weight of a segment; $`\lambda_A`$ is the label function of an arc, $`\lambda`$ a measure; $`\omega_{J,z}`$ is a probability on arcs, $`\omega`$ denotes the random grids; $`\tau`$ is an edge in 1.2, and the parameter from here on."

Not a finding: in the table of 1.4 the condition $`K_A\ge128/\varepsilon'`$ is stronger than the proofs need. This is harmless.

## 3. Quotations from the appendices

Every quotation agrees with what is proved, and the hypotheses hold at each place of use.

| Quoted (line) | Used in | Hypotheses checked |
|---|---|---|
| [G], Proposition G (882) | S.0, 4.2 | $`𝗌=1`$, $`f_*=0`$, $`L=10\ell`$, $`c_1=1`$ (strands are $`2\theta_0`$-Lipschitz on all of $`I_P`$); finite $`𝒲`$ with $`m_w>0`$; index sets $`ℐ_k\cup\{0\}`$, all probabilities positive; $`\bar\eta\le1`$. Box, strands and weights depend on the arcs of all $`J'`$, so on all $`f_i,\pi_k`$, but not on the random $`J`$. This is what §0.1 of [G] permits |
| [G], Lemma G1 (904) | (n4), (2.5) | Functions on all of $`ℝ^2`$; disc inside a square; conditions on other labels are allowed |
| [R], Lemma 1 and Section 3 to (3.2) | 1.2, Prop. 1.2 | $`\varepsilon'\le\frac18`$; weights $`c_k`$ for $`\frac1n`$ and $`2\varepsilon_0`$ for $`\varepsilon_n`$; (1.1), (1.2) are proved again in 1.2 |
| [R], Lemma 2; [P], Lemma 2.1 | 2.1 | $`K_A\ge C/\beta`$, $`\beta_1\le c\beta/K_A`$, $`h_0\le1/V_0`$; all in 1.4 or in the choice of $`h_0`$ |
| [P], (2.3) | (2.2) | The condition on $`\tau K_A`$ is the one in the table of 1.4 |
| [P], Lemma 2.4, geometric part | Lemma 2.3 | Uses only (2.2) and the angles, no labels |
| [P], Lemma 3.1 | Section 3 | Arbitrary $`B_j\subset F_j`$; uses $`T\ge\ell_b`$ and $`D=0`$ or $`D\ge\frac12h_1`$ |
| [P], (4.1), (4.2) | 4.1 | $`\sigma_j`$ and $`\frac1{20}\delta_j`$ are bounded, with Lipschitz constant $`\le\frac1{20}`$ |
| [P], Lemma 4.1(i) | Lemma 4.1 | Uses $`\sigma_j\le c_\sigma s_j`$, its Lipschitz constant, (4.1) and the definition of $`𝒯`$; true for the $`D_j`$ of the main text |
| [P], 6.1 | 6.1 | Lemma 2.1 only |

The list in 8.1 is complete for Sections S and 1 to 7.

## 4. The order of the parameters

Each entry depends only on entries above it. I compared every inequality of the table in 1.4 with the places where it is used.

| Chosen | From | Needed for |
|---|---|---|
| $`\bar A,\ \hat A,\ A_2,\ A_3,\ A_0,\ K_2,\ c_D`$ | nothing (absolute) | the Lipschitz constant |
| $`\varepsilon',\varepsilon_0,\varkappa,\beta_0`$ | $`\delta,A_0`$ | Proposition 1.2 |
| $`\theta_0,\beta_5,\beta`$ | $`\beta_0,\hat A,\varepsilon'`$ | $`2\hat A\theta_0\le\frac{\beta_0}{50}`$ in (P2) |
| $`K_A\to\tau\to C_0\to\beta_1\to K_0`$ | $`\varepsilon',\theta_0,\beta`$ | (2.2), Lemma 2.1; $`C_0`$ does not depend on $`\beta_1`$ |
| $`\theta\to K_3,K_4,K_6`$ | $`C_0,\beta_0`$ | $`C_0\theta\le c_0\beta_0`$; layers |
| $`\epsilon_2\to m_0\to K_7,K_8\to\epsilon\to c_\sigma\to K_9`$ | the above | (5.2), (6.1), (6.2), (6.4), Case I.2 |
| $`\eta,\kappa,\theta_3,\eta_S`$ | $`K_6,\dots,K_9`$ | "small" quantities |
| $`\nu_4\to\nu_2\to\nu_3\to(\eta_k)`$ | the above | the negligible quantities |
| system: $`q,\pi_k,c_k,f_i,y_i`$ | $`𝜼,\varepsilon_0`$ | |
| $`h_0`$ | the system | Lemma 2.1 |

The dangerous direction would be a dependence of $`\hat A`$ on $`\theta_0`$, because $`\theta_0`$ is chosen from $`\beta_0`$, hence from $`A_0`$. There are two candidates. The number of indices in Lemma S2 does not depend on $`\theta_0`$, because the quotient of areas contains neither $`\theta_0`$ nor $`|I|`$. The quotients $`\eta_S/\theta_0`$ in (S5) are at most $`c\eta`$, because $`\eta_S`$ is chosen later.

## 5. Single points

**(a) Reduction to finite systems.** Correct.
* Signs and constants are absorbed when the two sequences are normalized, before the groups are formed.
* The first use of Mazur's theorem gives (0.2) with prescribed $`\eta_k`$. The second is uniform in the selection, because it takes place in $`C(\Omega\times B_{X^{**}})`$.
* (0.3) holds for all $`K`$, because the convex combination is one of absolute values.
* The numbers $`q,c_k`$ come after $`𝜼,\varepsilon_0`$, as Theorem Q′ needs it. Omitting the $`k`$ with $`c_k=0`$ does not renumber the $`\eta_k`$.
* The parameters of 1.4 are in order (Section 4).

**(b) Theorem S.** Correct.
* *Role of rarity.* It enters in three places only: $`\varepsilon_*`$ in (W1) and (W2), the flatness events in Lemma S0, and (n4) through Lemma G1.
* *Labels that are not rare.* "Switched off" has probability $`\frac12`$. It is never exceptional, because $`ℙ^{k,0}\le2ℙ`$ by (S.2). More generally, a value with $`ℙ(i_k=i)\ge\nu_3/\nu_2`$ has no exceptional points, so the correction acts only on very rare labels.
* *Extreme cases.* If no point is a reference point ($`ℋ=\emptyset`$), the law without $`k`$ is used alone, and $`U_{J\setminus k}+f_{k,i}`$ is $`(\bar A+1)`$-Lipschitz in $`y`$. If two points have different exceptional labels, each is an allowed reference point for the other. So both are near, and both are compared with $`U_J`$.
* *Contradiction with $`\delta`$.* The mean of $`\sum_kc_k\langle f_{i_k},y_{i_k}\rangle`$ is at least $`\frac\delta4`$, since a label is active with probability $`\frac12`$. The construction bounds it by $`A_0(2\varepsilon_0+6\varepsilon')+\frac{2\beta_0}\varkappa+2A_0(\varkappa+\frac{2\beta_0}\varkappa)\le0.0697\,\delta`$.

**(c) Strands, squares, losses.** Correct.
* *The scale function.* $`\sigma_j\le c_\sigma s_j`$ makes $`\ell(P)`$ so small that the interval $`𝐈(p)`$, of length between $`100\,\ell`$ and $`200\,\ell`$, belongs to the phase (in a last phase the whole box lies over one piece). $`\sigma_j\le c_DD_j`$ gives $`D_j\ge10^4\ell`$ on a law square, so any two active directions differ by less than $`\theta_0`$.
* *What is a flow here?* Proposition G needs less than a flow: finitely many functions $`Y_w`$, 1-Lipschitz on the whole interval, with positive weights. Crossings, equal strands and repeated passages are allowed. The main text needs no disintegration.
* *Why the $`Y_w`$ are of this kind.* $`Y_w`$ is defined on all of $`I_P`$ by an infimum and is $`2\theta_0`$-Lipschitz ("bounded velocity"). $`|Y_w-y_P|\le(0.73+0.12+\beta_5)\ell<\ell`$, and $`5\ell`$ is allowed.
* *A curve that passes the same place many times* gives several pairs $`(A,𝐈)`$, hence several strands. Lemma 4.1 counts them by the length of the curve, not by the number of passages.
* *Equal or nearly equal positions* are covered. (S2) is a statement on positions, and equal positions are the case $`r=0`$ of Lemma 6.2. The finite set $`𝒜_*`$ lies over crossings of pieces, and these are removed from $`𝒫`$.
* *Losses.* Each lost set has small $`\lambda`$-measure, weighted with $`ℙ^{l(\zeta)}`$:

| Lost | Bound |
|---|---|
| points outside $`𝒯`$ | $`3(\beta+\nu)`$ |
| phases that are not base points | $`\nu`$ (Lemma 4.2) |
| base points that are not good (layers, not kept, not flat) | $`2C_0(32\theta+C\nu_4+\nu)`$ |
| bad exceptional scales | $`2m_0(\theta_1+2\nu)`$ |

**(d) Gluing.** Correct.
* There is no function on the whole plane and no partition of unity between squares. $`𝖴_J`$ is defined only on good strand points. *Points in layers get no value*, because (G2) excludes them.
* The extension is made for each chain separately, by McShane's formula, inside the proof of Proposition 1.2.
* The Lipschitz constant is $`A_0=A_2+12A_3+2=1092\hat A+69`$. It is absolute. Section 6.B explains why the number of levels does not enter: two recursions (4.6) for neighbouring points meet after at most one step.
* The sum over the phases of one point is geometric by (6.5).
* The slope along a strand is that of $`f_J`$ up to $`\eta_S+\hat A\theta_0`$, by (S3) on countably many sets. The labels other than the own label contribute at most $`\sum\eta_k`$ in the mean.

**(e) Own examples.** No counterexample to Theorem S or to the final estimate.
* *One long thin curve* (rectangle $`1\times h`$, different labels on the long sides). [R], Lemma 1, cuts it into U-shaped arcs of length about $`h/\varepsilon'`$. If $`f_i`$ is flat on the opposite side, an increase of order $`\delta h/\varepsilon'`$ along the arc contradicts the distance $`h`$ of its ends as soon as $`\varepsilon'\ll\delta/A_0`$. This is how Proposition 1.2 works.
* *Many copies of one curve with different labels.* For exact copies all $`y_i`$ of a group are the same functional, and (0.2) contradicts (0.1), so there is no such system. Slightly shifted copies are parallel strands of one law square.
* *A curve run forth and back.* Only folded arcs of length $`h_0`$ remain. Their points have only a last phase, and the two halves have equal positions, which the construction allows.
* *Spiral.* Arcs of about one turn. Neighbouring turns are nearly parallel strands of one law square.
* *A curve dense in a square* (Hilbert polygon). Transversal strands make $`\sigma_j=c_DD_j`$ small, and Lemma 2.3 replaces the law.
* *All scales.* A typical point has at most $`C_0`$ phases and $`m_0`$ exceptional scales, by the martingale argument for Lemma 2.1.
* *Against Theorem S:* all points exceptional for one label; an exceptional strand between good ones; good points that converge to an exceptional one (a crossing, hence in $`𝒜_*`$); two exceptional labels; exceptional and good strands with equal positions. All are covered.

**(f) Known facts.** No contradiction found.
* *Weakly null sequences.* $`|n|^{-1}e^{in\cdot x}`$ is not weakly null in $`C^{(1)}(𝕋^2)`$, since its derivatives do not tend to 0 at fixed points. Disjoint bumps $`f_n`$ are weakly null, but functionals $`y_n`$ with $`\langle f_n,y_n\rangle\ge\delta`$ have a subsequence equivalent to the basis of $`\ell_1`$, because all sums $`\sum\pm f_n`$ are bounded.
* *Known failure for $`\dot W^{1,1}`$ and $`BV`$.* In the plane the divergence-free $`L^1`$-fields form a space $`E\cong\dot W^{1,1}`$, and $`\mathrm{Lip}_0(ℝ^2)=E^\perp`$. A bad sequence in $`E`$ with functionals in $`E^*=L^\infty/E^\perp`$ says something about the quotient $`L^\infty/\mathrm{Lip}_0`$, not about $`\mathrm{Lip}_0`$.
* *Other norms.* $`W^{1,p}`$, $`1<p<\infty`$, is reflexive and fails the property. The proof does not apply there, because (W0) and (P1) are statements on Lipschitz constants.
* *Complemented Hilbert spaces.* $`\mathrm{Lip}_0(ℝ^d)`$ contains $`\ell_2^d`$ well complemented (linear functions). This excludes a bound uniform in $`d`$, not the case $`d=2`$. Theorem Q′ implies that the $`\ell_2^n`$ are not uniformly complemented in $`\mathrm{Lip}_0(ℝ^2)`$. I know no fact against this.
* *Vector-valued version.* For $`\ell_2`$-valued functions the statement is false ($`f_i=x_1e_i`$). The proof stops there, as it must: (2.1) and Lemma S0 use rarity for scalar derivatives.
* *The predual.* A violating sequence $`(y_n)`$ could not lie in $`ℱ(ℝ^2)`$, which has the property by the result of Mason quoted in 0.1.

**(g) Form.** In order.
* The author line is exactly "Curated by Paata Ivanisvili", also in the PDF metadata. There is no affiliation, address or e-mail.
* Abstract and 8.4 say that the proofs were generated using Grok Bot using Grok Build, and that no human has checked them. 8.4 adds that there is no independent second proof.
* No name of an agent and no internal path. The folder named in 8.4 is public and contains the six files.
* Abstract and 0.1 claim exactly $`k=1,d=2`$. In 8.4 there is a free place for the audits of the paper.

## 6. Second derivations

The two most critical steps are, in my view, the interpolation in Section S (A) and the comparison of two points of different squares and levels (B).

### 6.A The interpolation by random Whitney squares

This replaces Lemma S2. It gives Lemma S3(b) and the estimate of $`c_J`$ in Case B of (S5) by one inequality.

Fix $`(k,i)`$ with $`ℋ\ne\emptyset`$, and define $`d`$ by the same formula on $`ℝ^2`$. In the coordinates $`(\theta_0t,y)`$ the norm $`\|\cdot\|`$ is the $`\ell_1`$-norm, and $`d`$ is 1-Lipschitz. Take a random dyadic grid $`g`$ in these coordinates, as in 4.1, with a largest side above the values of $`\frac1{20}d`$ at all positions considered. For $`d(x)>0`$ let $`Q_g(x)`$ be the largest grid square $`Q\ni x`$ with $`\ell(Q)\le\frac1{20}d`$ on $`Q`$.

*Step 1.* The parent of $`Q`$ contains a point with $`d<40\,\ell(Q)`$ and has $`\ell_1`$-diameter $`4\ell(Q)`$. So $`\frac1{44}d(x)<\ell(Q)\le\frac1{20}d(x)`$, and at most two side lengths are possible for given $`x`$.

*Step 2.* If $`x'\in Q_g(x)`$, then $`Q_g(x')=Q_g(x)`$. A grid with side $`\ell`$ separates $`x`$ and $`x'`$ with probability at most $`\|x-x'\|/\ell`$. Hence
```math
ℙ_g\bigl(Q_g(x)\ne Q_g(x')\bigr)\le\frac{88\,\|x-x'\|}{d(x)} .\qquad(1)
```

*Step 3 (reference points).* Let $`\{x_a\}`$ be a maximal family in $`\{d>0\}`$ with disjoint balls $`B(x_a,\frac1{20}d(x_a))`$. Let $`z_a\inℋ'`$ with $`\max(\|x_a-\hat x(z_a)\|,D(z_a))<\frac32d(x_a)`$. For a square $`Q`$ with centre $`c_Q`$ let $`a(Q)`$ be the first $`a`$ with $`\|x_a-c_Q\|\le\frac18d(x_a)`$; it exists, as in the proof of Lemma S2. For $`Q=Q_g(x)`$ and $`a=a(Q)`$ we have $`\|x-c_Q\|\le\ell(Q)\le\frac1{20}d(x)`$. This gives $`0.8\,d(x)\le d(x_a)\le1.2\,d(x)`$, $`\|x-x_a\|\le0.2\,d(x)`$, and
```math
\max(\|x-\hat x(z_a)\|,D(z_a))\le2d(x).
```
For given $`x`$ at most $`(0.24/0.04)^2=36`$ indices occur, because the balls $`B(x_a,0.04\,d(x))`$ are disjoint and lie in $`B(x,0.24\,d(x))`$. The numbers $`\varphi_a(x)=ℙ_g(a(Q_g(x))=a)`$ have all properties of Lemma S2, the last one by (1).

*Step 4.* For $`d(\hat x(p))>0`$ put $`c_J(p)=\sum_a\varphi_a(\hat x(p))\,𝖣_J(\hat x(z_a))`$. This is the mean over $`g`$ of the value at the reference point of the random square. Use the same grid for $`p`$ and $`p'`$. Then for **every** number $`D^*`$
```math
|c_J(p)-c_J(p')|\le2\,ℙ_g\bigl(Q_g(\hat x(p))\ne Q_g(\hat x(p'))\bigr)\max_{z\in\mathrm{Ref}(p)\cup\mathrm{Ref}(p')}|𝖣_J(\hat x(z))-D^*| .\qquad(2)
```

*Lemma S3(b).* Let $`m=\max(\|\hat x(p)-\hat x(p')\|,D(p),D(p'))`$ and $`d=d(\hat x(p))`$. If $`d\le4m`$, use (a), as in the text. If $`d>4m`$, take $`D^*=𝖣_J(\hat x(p))`$. The reference points are within $`3d`$, so by (o) the maximum in (2) is at most $`C(\bar A+1)d`$. By (1) the probability is at most $`88m/d`$. The product is $`C(\bar A+1)m`$.

*Case B of (S5).* Take $`D^*=𝖣_J(x_*)`$. The reference points of $`p,p_1`$ are within $`3d_*`$ of $`x_*`$, so by (S.10) with $`b=d_*`$ the maximum is at most $`4c_1\eta d_*`$. The probability is at most $`C\rho/d_*`$, since $`d(\hat x(p))\ge\frac23d_*`$. So $`|c_J(p)-c_J(p_1)|\le Cc_1\eta\rho`$. $`\square`$

*Comment.* The factor $`\eta`$ in Case B cannot be dropped. With only $`C(\bar A+1)\rho`$ there, the constants $`K_3`$ (Case II(b)) and $`K_7`$ (Lemma 6.1(β)) would enter $`A_0`$, and the order of the parameters would break down. The inequality shows where the factor comes from. At distance $`d_*`$ the correction varies only by $`\eta d_*`$, and two points at distance $`\rho`$ see the same square except with probability $`C\rho/d_*`$.

### 6.B Proposition 5.2 in one piece

For $`q\in F_i`$, $`i\ge2`$, with an attached base square, write $`q^+:=o(Q_i(x(q)))\in B_{i-1}`$. Then $`V(q)=\widehat W(q)+V(q^+)`$. If $`q,q'`$ have the same level $`i`$ and lie in the same base square (or $`i=1`$), then $`V(q)-V(q')=\widehat W(q)-\widehat W(q')`$.

*Claim: for $`p,p'`$ as in the Proposition this happens after at most one step.* Let $`j'\le j`$, so $`j'\in\{j-1,j\}`$. Put $`n=j`$ if $`j'=j`$ and ($`j=1`$ or $`\delta_j(x)\ge K_3R`$); put $`n=j-1`$ otherwise. The *carrier* $`a`$ of $`p`$ is $`p`$ if $`p`$ has level $`n`$, and $`p^+`$ if $`p`$ has level $`n+1`$; likewise $`a'`$ for $`p'`$. Let $`\Delta`$ be the maximum of $`\delta_j`$ at those of the points $`x,x'`$ that belong to level $`n+1`$, and $`\Delta=0`$ if there is none.

By (5.2) and (5.3) the points of level $`n+1`$ have attached base squares, $`\Delta<(K_3+1)R`$, and
```math
|x(a)-x|,\,|x(a')-x'|\le1.7\Delta,\qquad D(a),D(a')\le\max(R,1.6\Delta).
```
If $`n\ge2`$, then $`x(a),x(a')\in Q_n(x)`$, because $`x`$ is not in the layer (for $`n=j`$ use $`\theta K_3=100`$, for $`n=j-1`$ use (5.2)). The terms $`\widehat W`$ of the points of level $`n+1`$ are at most $`\eta R`$. Hence
```math
𝖴(p)-𝖴(p')=f_J(x)-f_J(x')+\widehat W(a)-\widehat W(a')+O(2\eta R).\qquad(3)
```
Let $`P=P_n(x)`$, and $`K=K_4`$ for $`n=j`$, $`K=K_6`$ for $`n=j-1`$.

1. $`\ell(P)\ge KR`$, $`\Delta\le3R`$. All points lie in $`P`$, and $`a,a'`$ are active and kept. (S2) with $`12R`$, (G7) for $`a,a'`$ and $`\mathrm{PF}(\cdot,4\delta_j)`$ bound (3) by $`(12\hat A+2\cdot5.1+4\cdot4.8)R`$ plus small terms.
2. $`\ell(P)\ge KR`$, $`\Delta>3R`$. Then $`p'`$ has level $`j`$ (otherwise $`\Delta=\delta_j(x)\le R`$), and $`\delta_j(x),\delta_j(x')\ge2R`$. So $`x'\in\bar B(x,\frac12\delta_j(x))`$ and $`a,a'\in𝒪(p)`$. (G6) bounds $`\widehat W(a)-\widehat W(a')`$ by $`\eta K_3R`$, and $`\mathrm{PF}(x,4\delta_j(x))`$ bounds $`f_J(x)-f_J(x')`$ by $`(1+4\kappa K_3)R`$. Together $`\le3R`$.
3. $`\ell(P)<KR`$. Then $`|\widehat W(a)|,|\widehat W(a')|\le4\eta KR`$. And $`|f_J(x)-f_J(x')|\le5R`$: by $`\mathrm{PF}(x,s_j(x))`$ if $`n=j`$ and $`s_j(x)\le K_9R`$, and by Lemma 2.3 with the witnesses of $`p`$ for $`D_n(x)`$ in all other cases. Together $`\le6R`$. $`\square`$

So $`A_2`$ is absolute for a structural reason. (3) has two main terms $`\widehat W`$ whatever the number of levels is, and $`K_3,K_4,K_6,K_9`$ appear only with a factor $`\eta`$ or $`\kappa`$. Lemma 6.1 is the same argument for all points of a small disc at once: (N1), (N1′) say that all recursions meet after at most one step, and (S2) or (S5) compares what remains.

### 6.C Lemma S1 without Bessel's inequality

Let $`\varphi=𝟏_{𝖲_J(p)^c}`$, $`B_{k'}=\{k'\in K_p(J)\}`$, $`X=\sum_{k'}𝟏_{B_{k'}}`$, $`b=𝔼X`$. By the definition of $`𝒩_{k',i}`$, $`𝔼[\varphi X]\ge\nu_2b`$. The $`B_{k'}`$ are pairwise independent, so $`\mathrm{Var}\,X\le b`$ and
```math
𝔼[\varphi X]\le b\,𝔼\varphi+(𝔼\varphi)^{1/2}(\mathrm{Var}\,X)^{1/2}\le\nu_3b+(\nu_3b)^{1/2}.
```
Hence $`b\le\nu_3/(\nu_2-\nu_3)^2\le4\nu_3/\nu_2^2`$, the same constant, for every $`q`$. $`\square`$

## 7. Tests

Numerical evidence only; nothing here is part of a proof. The programs and their outputs are named here with their file names. No violation occurred.

* **`test_gluing.py`** (Sections 3–6). The parameters satisfy all inequalities of the table in 1.4 that are used there (for example $`\epsilon_2=10^{-19}`$, $`\epsilon=10^{-8}`$, $`K_6=4\cdot10^8`$, $`\hat A=2`$). Positions are exact, with scales down to $`10^{-230}`$ and up to 8 levels. The corrected laws are arbitrary functions with (S2) and (G5), and squares that are not attached get huge random values. 180 configurations, 178 050 strand points:

| Statement | Pairs | Largest ratio | Bound |
|---|---|---|---|
| Prop. 5.2, I.1 | 10 589 | 1.41 | 55 |
| Prop. 5.2, I.2 | 178 190 | 1.00 | 55 |
| Prop. 5.2, II(a) | 27 749 | 1.47 | 55 |
| Prop. 5.2, II(b) | 1 794 | 1.00 | 55 |
| Prop. 5.2, III | 99 593 | 1.00 | 55 |
| Lemma 6.1 (α) / (β) | 394 081 / 1 042 817 | 0.23 / 0.53 | 366 |
| (6.5) | 18 759 | 0.50 | 732 |
| Lemma 6.2 | 24 265 | 1.46 | 2253 |

* **`test_theoremS.py`** (Theorem S, exact probabilities over all $`J`$, many scales). With $`q=3`$ and $`q=4`$ there were $`2.2\cdot10^9`$ pairs of kept points, $`10.4\cdot10^6`$ of them with two different exceptional labels. (S2) holds with $`0.28(\bar A+1)`$ and (S3) with $`0.25\,\theta_0(\bar A+1)`$. There is no growth over the scales. In 4449 tests of (S5), 219 of them in Case B, the kept points of $`E`$ differ from $`v`$ by at most the oscillation measured in (n2)–(n4), and the other kept points by at most this oscillation plus $`60(\bar A+1)\max(D(p),\theta_3\rho)`$.
* **`test_chains.py`** (Section 1; [R], Lemma 1). Thin rectangles, a segment run six times forth and back, a spiral, a Hilbert polygon, zigzags at all scales, random polygons: (i)–(iv) of Lemma 1 hold. In 24 random systems (1.1), (1.2), Lemma 1.1 and the estimates of Proposition 1.2 on and off $`G_{𝒞}`$ hold, with quotients at most 0.76.
* **`test_random_whitney.py`** (constants of 6.A): $`2.19\le2.2`$; $`45\le88`$; $`1.18\le1.2`$; $`0.18\le0.2`$; $`1.81\le2`$; 13 indices.

## 8. Comparison with the earlier reports

After my verdicts were fixed I read the published audits 3, 4, 5 and 6 of the main text and the lists of the changes that were made when the paper was composed from the notes. They reach the same conclusions and mostly the same numbers, and nothing in them contradicts my derivation. The corrections they asked for are carried out; I checked these passages as part of the text. Audit 6 has second proofs of Lemma S1 (close to 6.C) and of (S1)–(S4), but none for (S5). 6.A supplies one for the critical estimate there.

## 9. Readability

An expert can read the main text without the six older notes. It is dense, with about forty parameters and many events. Section 0.3, the table in 1.4, the comment after Theorem S and the table in 8.1 make it possible and should stay. I found no superfluous passage. The two hardest places for a new reader are Case II of Proposition 5.2 (F2 helps a little) and the recursion (4.6). There the remark that two recursions meet after at most one step would be a good guide, but correctness does not need it.

## 10. Limits of this audit

* Appendices G, V and B are taken as given. If Proposition G or Lemma G1 were wrong, the main text would not stand.
* I compared the quoted statements of [R] and [P] with their proofs in the paper and found them correct, but these appendices are the part of another auditor.
* I did not open the quoted literature. The answers in (f) rest on what I know and can derive, not on a search.
* Not read: the comparison of the paper with the notes that the author had made, his notes on the references, audit 1, and four of the five audits of the other texts. Audit 2 and the remaining one of the five are my own earlier reports.
