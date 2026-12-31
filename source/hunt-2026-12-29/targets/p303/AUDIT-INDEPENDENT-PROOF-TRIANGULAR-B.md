*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is `INDEPENDENT-PROOF-TRIANGULAR.md`, Sections 6 to 8 and 10. The report calls the first version of the text v1 and the final version of its author v2; the published text is v2 with the changes named in its first paragraph. Findings 1 to 6 are repaired in v2, findings 7 to 11 in the published version. For finding 8 the four missing programs were added. The program `paths.py` is not among the programs of the proof; it is in the folder of this audit, because `c17_double_vs_mp.py` examines it. sha256 of the original report: `2d0eaaf985d0353f8791edcc77a52ddb42f998bca320eaf218e3858c9c6e97cd`.*

# Audit by auditor B: Sections 6, 7, 8 and 10 (with Section 0)

Text: "The return operator of the three-direction coined walk on the plane has three different eigenvalues for almost every coin" (`INDEPENDENT-PROOF-TRIANGULAR.md`).

| Version | Size | sha256 |
|---|---|---|
| v1, the first version | 52484 bytes | 855af2284d0663ffecce987a60fe78fca42a8b561943e26b75dd37972cf4db55 |
| v2, the author's final version | 55002 bytes | dc60a4773f4e8d4cc34b090b6da7cc08ab5e60dfae665a44a269c5c451e24ae3 |

I give a verdict for both. I finished examining v1 before I opened v2. 30 December 2026.

## 1. Result

**Final version (v2), my part as a whole: VALID.** I found no gap and no wrong step. Nothing in the mathematics of Sections 6, 7, 8 or 10 has to be changed.

**v1, my part as a whole: VALID WITH MINOR FIXES.** Two things were wrong, neither with an effect on the proof: three inequalities in a table of Section 8.7 were false in the last printed digit, and one sentence of Section 10 misreported the source (the paper of Bourgain, Grünbaum, Velázquez and Wilkening that asks the question). v2 repairs both.

What is still open in v2 is wording and the set of programs that goes with the text (findings 7 to 11). I recommend settling findings 7 and 8 before publication.

The verdict rests on derivations: every formula and every inference of Sections 6 to 8 was re-derived by hand or by exact algebra with my own programs. For the step I consider most critical, the Claim of Section 6, I give a second proof (Section 6 below). The numerical tests are only supporting evidence.

## 2. Verdicts

| Item | v1 | v2 |
|---|---|---|
| Section 0, Theorem 1: statement and plan, as far as they rest on Sections 6 to 8 | VALID | VALID |
| Section 6, reduction to parameters; "the Claim implies Proposition 9" | VALID | VALID |
| Section 6, (6.1) to (6.4) | VALID | VALID |
| Section 6, statements (a), (b), (c) | VALID | VALID |
| Section 6, statement (d), only in v1 | VALID, but not needed | removed |
| Section 6, partition of $`𝒟`$ and table of the types | VALID | VALID |
| Section 6, principle (T), called (H) in v2 | VALID | VALID |
| Section 6, Claim: types I, A, B, C, D, E | VALID | VALID |
| Proposition 9 | VALID | VALID |
| Section 7, continuity of $`R`$ at $`C_*`$ and at every $`E\pi C_*\pi^*F`$ | VALID | VALID |
| Sections 8.1 to 8.6, (8.1) to (8.15), with the decay lemma | VALID | VALID |
| Section 8.7, (8.16) and Theorem 2 | VALID WITH MINOR FIXES | VALID |
| Section 10 | VALID WITH MINOR FIXES | VALID |
| **My part as a whole** | **VALID WITH MINOR FIXES** | **VALID** |

## 3. Findings

### Repaired in v2

**1. Section 8.7, table of $`t_n`$, $`s_n`$, "exact fractions; rounded up in the sixth decimal". Minor error, no effect on the proof.**
In v1 three printed inequalities are false: $`s_6\le.001355`$ (true value .001355130), $`s_7\le.000208`$ (true value .000208398) and $`t_8\le.000120`$ (true value .000120004). A fourth entry, $`s_5\le.000397`$, is true but not the rounded-up value. Correct entries: $`s_5`$ .000396, $`s_6`$ .001356, $`s_7`$ .000209, $`t_8`$ .000121. The sums become .017179 < .0172 and .027888 < .0279, so nothing else changes.
*v2: repaired.* Four entries were changed, not two as announced, and they are exactly these four. I checked all 14 entries of v2 and both sums with exact fractions.

**2. Section 10, second item. Minor factual error.**
v1 speaks of "the three coins tabulated for this lattice in the source". The table in Section 4.2 of arXiv:1302.7286v1 has only two coins for the hexagonal lattice, $`C_G^3`$ and $`C_0^3`$. The Fourier coin $`C_F^3`$ appears only in a figure, and its eigenvalues are not given.
*v2: repaired* ("the three-state coins named in the source"). The new wording in Section 12 ("the two three-state coins in the table of the source") is right, too.

**3. Section 6, statement (d). Wording.** True, but used nowhere. *v2: removed*, correctly.

**4. Section 6, coordinates $`(\ell,\tau_1,\tau_2)`$ on region II. Wording.** v1 cites Lemma 3(b). That the image of the cone $`𝒦`$ lies in region II also needs an argument from the proof of Lemma 3: $`h`$ crosses zero only upwards, so a zero $`\ell^2>0`$ forces $`h(0)<0`$. *v2: repaired* ("By Lemma 3(b) and its proof").

**5. Section 6, types B, C and D. Wording.** v1 states the formula for $`b_2-b_1`$ only for $`0<t\le1`$ (type B), but type D uses it for $`t>1`$, too. In type C, and for the points of type D reached by scaling up, v1 does not say that they lie in $`ℬ`$; they do, by (a). *v2: repaired*: (6.5) comes with the range in which it holds, and the membership in $`ℬ`$ is stated in each case.

**6. Section 6, reduction. Wording.** v1 does not say why the form $`E\pi C_*\pi^*F`$ of the limit survives the two symmetries. *v2: repaired* ($`\bar C_*=C_*`$, and $`\pi^*E\pi`$ is diagonal).

### Still open in v2 (none affects validity)

**7. Section 10, first item, and Section 11, third item. Wording; should be changed before publication.** "The claim", "both weaker targets" and "is said in the task" refer to the order that the author was given and that the reader does not see. Proposed texts:

- "It proves the statement for almost every coin. In particular the coins with three different eigenvalues contain an open dense set of full measure."
- "L. Eriksson (2026) is reported to have given an explicit coin with three different eigenvalues. I have not read that text and do not use it; Theorem 2 is an independent explicit example."

**8. Section 12 and the program folder of v2. Editorial; should be settled before publication.**

- `coef2.py` is cited but is not in the folder. `haar.py` needs `rwalk.py` and the compiled `walk.c`. `paths.py` needs `chambers.py`, which also stands behind the sentence on 600 random parameters. All four files exist in the author's working folder and should be added.
- `paths.py` works in double precision and prints 174 of 200 failures for type B and 179 of 200 for type C with $`e_1<1`$. A reader who runs it will take this for an error in the proof. It is rounding: every failure lies within $`10^{-4}`$ of $`r^*`$, where the $`\beta`$-interval is typically less than $`10^{-14}`$ wide. With 50 digits all 353 paths pass. The text cites only the 60-digit run (`paths_mp.py`), which is clean. Leave `paths.py` out or add this explanation.

**9. Section 3, (3.4), as used in Section 6. Wording.** (3.4) is stated "at every critical zero", so for an existing coin. (6.4) uses it at $`(r,\beta_1)`$ and $`(r,\beta_3)`$, where no coin need exist; for $`K<\ell`$ there is none, because $`S(r,\beta_1)<0`$. The proof of (3.4) is pure algebra and covers this. Proposed addition after (3.4): "This is an identity for real numbers $`\varphi_j,\Theta`$ that satisfy (3.3), with $`\beta:=\sum\varphi_j-\Theta`$; no coin is needed."

**10. Section 0, "Only textbook facts are used (…)". Trivial.** The list omits the existence theorem for ordinary differential equations (Lemma 1(b)), dominated convergence and Parseval.

**11. Section 10, "It says nothing about single coins in $`𝒩`$". Harmless.** Taken literally, Theorem 2 contradicts this, because $`C_*\in 𝒩`$; the text says so itself two sentences later. One could add what is in fact proved: by Section 7 and Theorem 2, all coins in a neighbourhood of every $`E\pi C_*\pi^*F`$, also those in $`𝒩`$, have three different eigenvalues.

## 4. Interface with Sections 1 to 5 and 9

Each statement is used as it is proved.

- **Section 6** uses (N1) to (N5) as defined in Section 4, (2.1) to (2.3), Lemma 1(b), Lemma 3(b) with its proof, and (3.4) (see finding 9). Lemma 1(b) needs a piecewise $`C^1`$ path in $`ℂ^3\times S^1`$ with $`S>0`$; the piecewise linear path in $`(r,\beta)`$ gives one.
- **Section 7** uses (3.3), which needs only $`g>0`$, so $`r_1=r_2`$ is allowed. It uses Lemma 5, which needs only that $`z_0`$ has no critical zero; (5.1) then follows from (3.1). Lemma 5 does not require a regular coin, so $`C_*\in 𝒩`$ does no harm. It also uses (1.2) to (1.4).
- **Section 8** uses only Section 1: (1.1), (1.2), (1.4) and the equation $`A=1-M^{-1}`$.
- **Section 9** uses Proposition 9, the continuity of $`R`$ at every $`E\pi C_*\pi^*F`$, and Theorem 2. The discriminant does not change under unitary conjugation, so its value at the limit coin is $`\mathrm{disc}(C_*)\ne0`$.
- The last sentence of Theorem 1 in v2 (the exceptional coins lie in a closed null set) follows from the last sentence of Section 9.

## 5. Seven groups of questions, (a) to (g)

**(a) Reduction and phases.**
- $`C\mapsto\pi C\pi^*`$ permutes the $`r_j`$, fixes $`\beta`$ and maps $`s`$ to $`\pm s`$. $`C\mapsto\bar C`$ maps $`\beta`$ to $`-\beta`$. Both preserve $`𝒩`$.
- For $`\beta\in\{0,\pi\}`$ a small change inside the open set $`\Omega'`$ suffices, because $`\Pi`$ is open where $`s\ne0`$.
- $`r\in ℬ`$ follows from (2.3), since the other three factors of $`S(r,0)`$ are positive for ordered $`r`$ with $`r_j<1`$.
- At the limit $`s=0`$, so (2.1) gives the moduli of $`C_*`$. After the first row and column are normalised, $`C'_{11}+C'_{12}=\frac13`$ with moduli $`\frac23`$ and $`\frac13`$. This is the extreme case of the triangle inequality, so the phases are forced.

**(b) (6.1) to (6.4), (a) to (d), continuity.**
- All identities hold exactly. The second part of (6.3) is Heron's formula for the triangle with sides $`1/r_j`$, and it is positive exactly because region II is the region of the triangle inequality. (6.3) is claimed and used only there.
- $`b_1,b_2,b_3`$ are continuous, because both definitions agree on $`V^2+\ell^2=1`$, on $`V^2+9\ell^2=1`$ and on $`v_M=1`$.
- $`\max(b_1,b_2)\le b_3\le\beta_{\max}`$ holds in every case. If $`V^2+9\ell^2\le1`$ this is (a) and (b); otherwise $`b_3=\beta_{\max}`$.

**(c) Table of types.**
- $`𝒟`$ is the disjoint union of the listed sets. The values $`-\beta_1,-\beta_3`$ are treated correctly: when $`S(r,\pm\beta_j)>0`$, $`\beta_j`$ lies in $`(0,\pi)`$, so $`-\beta_j`$ does not (mod $`2\pi`$).
- $`v_M\ge1`$: $`b_2=0`$, so A and B are empty; this is in the bases. $`e_1=1`$: $`b_2=\beta_{\max}`$, so C and D are empty, E is empty as well, and exactly A and B remain. $`\beta_{\max}=\pi`$: nothing changes. $`V>1`$ does not occur in $`ℬ`$, since $`r_1+r_2-r_0>V`$ in region II (own remark, not needed).
- Principle (T)/(H): in all uses $`N`$ is continuous, positive and homogeneous on an open convex cone, and continuous at the end point with $`N(x^*)=1`$. So $`N(x_t)>0`$, and the path has $`N=\nu(t)<1`$.
- Type B: the set $`\{e_1\le1\}`$ lies in the base, and scaling down stays in the base by (6.5).
- Type C with $`e_1>1`$: with $`y=\ell^2/(1-V^2)\in(\frac13,1)`$ fixed, the path stays in the base until the end.
- Type D: both directions of scaling to $`V^2+\ell^2=1`$ stay in the base and in $`ℬ`$.
- In every type the path ends at $`r^*`$, and $`\beta<\beta_{\max}(r)\to0`$ by (6.1).

**(d) Numerical test.** See Section 7 below: no failure, and exactly seven components.

**(e) Section 7.**
- The critical zeros at $`C_*`$ are one degenerate point (a double eigenvalue) for each $`z`$ with $`z^3=1`$, and two nondegenerate points for each $`z`$ with $`z^3=-1`$. I confirmed this by elimination over $`ℚ`$ directly from the definition, without (3.2) to (3.4).
- The other choice $`\Theta+\pi`$ only changes the names of the same points.
- For fixed $`z`$ with $`z^6\ne1`$, Lemma 5 at $`C_0=C_*`$ gives a function that is continuous in the coin, so $`M_C(z)\to M_{C_*}(z)`$. Six points of the circle have measure zero, and $`\|A_C\|\le3`$; so dominated convergence applies.

**(f) Section 8.**
- (8.1), the relations of 8.2 and the matrix (8.3) are right.
- For small $`w`$ the circle $`|x|=\frac12`$ contains $`x=0`$, $`x=w`$ and one zero of $`\mathsf q`$ near $`w/9`$. The other two zeros are near $`-3`$, and $`x=-1`$ is outside. So $`(x-w)/\mathsf q`$ has a single-valued root near the circle.
- The two certificates for $`h`$ are right, and $`h\mathsf y`$ is single-valued on the circle, so its derivative integrates to 0.
- The winding number of $`(a+\mathsf h)/(a-\mathsf h)`$ is $`2-1=1`$.
- (8.11) and (8.12) are right. The recursion for (8.11) has leading term $`n^2F_n`$, so the power series with constant term 1 is unique.
- (8.13), (8.14), the decay lemma (midpoint inequality for a convex function), (8.15) and the tail bounds are right.
- The factor 4 in (8.16) is right: $`\|M^{-1}\|\le2`$ gives $`\|M^{-1}G\xi\|^2\le4\|G\xi\|^2`$. Parseval is used on $`|w|=\rho<1`$ and then $`\rho\to1`$, so no boundary values are needed.
- The end is right: $`\psi_a`$ is an eigenvector by the symmetry $`1\leftrightarrow2`$, and on the span of $`e_0,\psi_s`$ the smaller eigenvalue is at most $`p(\psi_s)`$ and the larger at least $`p(e_0)`$.

**(g) Section 10.** In v2 every sentence is correct; for the wording see findings 7 and 11.

## 6. Second proof of the most critical step (the Claim of Section 6)

This is my own argument. It uses (a), (b), (c), (6.1), (6.3) and (6.5), which I derived separately. It does not use (H) or the paths of the text.

Fix $`x=(\ell,\tau_1,\tau_2)\in 𝒦`$ and move on the ray $`t\,r(x)`$, $`t>0`$. Take $`V,\ell,\gamma,v_M,e_1`$ at $`x`$; at $`t\,r(x)`$ they are $`tV,\,t\ell,\,\gamma,\,tv_M,\,t^2e_1`$. Put
```math
t_B=\frac1{r_1+r_2-r_0},\quad t_1=\frac1{\sqrt{V^2+\ell^2}},\quad t_e=\frac1{\sqrt{e_1}}=\frac1{\sqrt{V^2+3\ell^2}},\quad t_3=\frac1{\sqrt{V^2+9\ell^2}},\quad t_M=\frac1{v_M}.
```
Here $`t<t_B`$ means $`r\in ℬ`$. We have $`t_3<t_e<t_1<t_B`$, the last by (a), and $`t_e<t_M`$ by (6.3).

In the slice $`\{0<t<t_B,\ 0<\beta<\beta_{\max}\}`$ the walls are three arcs, each a graph over $`t`$:

- $`b_3`$ over $`(0,t_3)`$; it ends on $`\beta_{\max}`$ and lies above the other two by (b).
- $`b_1`$ over $`(0,t_1)`$; it ends on $`\beta_{\max}`$.
- $`b_2`$ over $`(0,\min(t_M,t_B))`$. There $`S=(1-t^2e_1)^2`$, so $`b_2`$ touches $`\beta_{\max}`$ exactly at $`t_e`$.

By (6.5), $`d=b_2-b_1`$ is strictly decreasing on $`(0,\min(t_1,t_M))`$. At $`t_e`$ we have $`d=\beta_{\max}-b_1>0`$. At the right end $`d<0`$: at $`t_1`$ because $`b_1=\beta_{\max}>b_2`$ (as $`t_1\ne t_e`$), at $`t_M`$ because $`b_2=0<b_1`$. So $`b_1`$ and $`b_2`$ cross exactly once, at a point $`t_c`$ with $`t_e<t_c<\min(t_1,t_M)`$, and $`t_c`$ depends continuously on $`x`$.

Hence the slice without the arcs consists of exactly six regions, each lying between two continuous graphs over one interval:

| Region | Interval |
|---|---|
| A | $`(0,\min(t_M,t_B))`$ |
| B | $`(0,t_c)`$ |
| C with $`e_1<1`$ | $`(0,t_e)`$ |
| C with $`e_1>1`$ | $`(t_e,t_1)`$ |
| D | $`(t_c,t_B)`$ |
| E | $`(0,t_3)`$ |

The ends of these intervals are continuous functions on the space of shapes $`𝒦/ℝ_+`$, which is connected. So each of the six families is connected. Region I gives one more connected set. **So $`𝒟`$ has exactly seven components.** The computer count found the same number independently.

Now let the shape tend to $`(0:1:1)`$, normalised by $`V=1`$. Then $`t_3,t_e,t_c,t_1,t_M,t_B`$ all tend to 1, $`r\to r^*`$, and $`\beta_{\max}\to0`$ by (6.1). Taking $`t`$ close to the right end of its interval gives points of each family arbitrarily near $`(r^*,0)`$. In region I take shapes tending to that of $`r^*`$ and $`t`$ close to $`t_B`$. Each component of the open set $`𝒟`$ is path-connected, so the Claim follows again. ∎

**The lift, explicitly.** This is a cross-check of Lemma 1(b). Let $`s>0`$ (for $`s<0`$ transpose the coin). From $`q_j^2-s^2=|c_kc_l-\delta\bar c_j|^2`$ one gets $`|q_j|\ge|s|>0`$ along the path, so $`q_j`$ stays positive. With constant phases $`a,b`$ the lifted coin is
```math
C_{01}=e^{ia}\sqrt{q_2+s},\quad C_{12}=e^{ib}\sqrt{q_0+s},\quad C_{10}=\frac{c_0c_1-\delta\bar c_2}{C_{01}},\quad C_{21}=\frac{c_1c_2-\delta\bar c_0}{C_{12}},
```
```math
C_{02}=\frac{\delta\overline{C_{10}C_{21}}-\bar c_1C_{01}C_{12}}{1-|c_1|^2},\qquad C_{20}=\frac{\delta\overline{C_{01}C_{12}}-\bar c_1C_{10}C_{21}}{1-|c_1|^2}.
```
I used these formulas for the numerical test of the lift.

## 7. Computer checks (my own programs unless stated)

| Check | Extent | Result |
|---|---|---|
| Identities (2.1) to (2.3), (3.4), (6.2) to (6.4), sine formulas, values at $`r^*`$ | exact | all correct |
| Paths of Section 6 | 50 digits; 1200 Haar coins and 240 points for each of the seven sets | no condition (N1) to (N5) met; ends within $`3\cdot10^{-8}`$ of $`r^*`$, $`\beta<1.3\cdot10^{-4}`$ |
| Paths from special base points: $`e_1=1`$, $`v_M=1`$, $`v_M>1`$, $`\beta_{\max}=\pi`$, $`V^2+\ell^2=1`$, $`V^2+9\ell^2=1`$, near the boundary of $`ℬ`$, region I; also very flat and thin shapes | 50 digits; 4743 paths | 0 failures |
| Components of $`𝒟`$ by union-find, conditions taken from the definitions | grids $`60^3,120^3,200^3`$ in $`r`$ with $`\beta`$-intervals; boxes of relative size 0.2, 0.02, 0.002 around $`r^*`$ | exactly 7: I, A, B, C with $`e_1<1`$, C with $`e_1>1`$, D, E |
| Lift to coins | 60 Haar coins | unitary to $`10^{-48}`$, sign of $`s`$ kept, normalised end coin within $`1.1\cdot10^{-5}`$ of $`C_*`$ |
| Number of critical zeros, counted by $`z^3`$ instead of $`z`$ | 60 parameters for each of the seven sets | constant on each set: 4 for I, A, D, E and 6 for B, C; no sign of an overlooked wall |
| Critical zeros of $`C_*`$ | exact elimination over $`ℚ`$ | only $`z^6=1`$ |
| Continuity at $`C_*`$ along $`C_*e^{i\varepsilon H}`$ | 4 directions, $`\varepsilon`$ from 0.3 to 0.001 | $`\lVert R(C)-R(C_*)\rVert`$ falls roughly in proportion to $`\varepsilon`$, for example from .151 to .0005 |
| Algebra of Section 8 | exact | all correct |
| Integrals (8.4), (8.5), (8.8) to (8.10), (8.12) and winding numbers | 30 digits, three complex $`w`$ | all agree |
| Walk with coin $`C_*`$ directly from the definition | exact, 180 steps | $`M_n`$ for $`n\le60`$ equals (8.3) with (8.14); the first 60 first-return amplitudes $`a_{3n}`$ equal those of $`1-M^{-1}`$ |
| $`R(C_*)`$ | numerical | eigenvalues 0.06097355, 0.22730342, 0.43275143; a separate boundary integral gives $`p(\psi_a)=0.2273034`$ |
| Tables and final inequalities of 8.6, 8.7 | exact fractions | v2 correct; v1 see finding 1 |
| Coins of the source, direct evolution, 900 steps | numerical | Grover 0.8017, 0.2412, 0.2412; $`C_0^3`$ 0.6366, 0.6366, 0.5465; so the model is that of the source |
| Author's `verify.py`, `coef2.py`, `haar.py`, `logcheck.py`, `paths_mp.py`, `chambers.py`, `rwalk.py` | run unchanged | all results as stated in Section 12 |

My own test programs first gave some false alarms: a component count of 6, three reports at $`v_M=1`$, and four for very thin shapes. The causes were in the tests (a tangential contact at $`e_1=1`$ that was jumped over, rounding, and an angle reduced mod $`2\pi`$ with coarse steps). After correction there was no exception.

## 8. Limits

- I did not audit Sections 1 to 5 and 9 beyond what my part uses. Proposition 8 (analyticity of $`R`$ outside $`𝒩`$) is with auditor A, and Theorem 1 as a whole depends on it.
- I opened no other text on this question and no report of another agent. I found no gap, so none was filled from elsewhere. The second proof in Section 6 is my own.
- After my verdict was formed I copied `coef2.py`, `rwalk.py`, `chambers.py` and `walk.c` from the author's working folder, only to check Section 12.
- From the source I read Section 4.2 of arXiv:1302.7286v1, not the published version.

## 9. Files

The programs `c1` to `c17`, `walk.cpp` and the outputs `out_*.txt` (those named `out_v2_*` are from the author's programs) are in `checks/independent-proof-triangular-audit-b/`.
