*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-BEYOND-THE-ENERGY-EXPONENT.md` (one file of 693 lines), Sections 4 and 6 and the order of the constants; line numbers refer to that file. The published version is divided into three files, and the numbers of the sections are the same. "Part A" is Sections 1, 2, 3 and 5 (`AUDIT-BEYOND-THE-ENERGY-EXPONENT-A.md`), "part B" is Sections 7 and 8 and once more 2.2 and 2.3 (`AUDIT-BEYOND-THE-ENERGY-EXPONENT-B.md`). All findings (F1 to F7) are carried out in the published version: F1 to F6 as one new point at the end of the list in 4.1, F7 in both ways that it offers. sha256 of the original report: 5dcb83b342f2150333a9b6a21705deeb016fb825ace12f733901548db37bfcde.*

# Audit C of `NOTE-BEYOND-THE-ENERGY-EXPONENT.md`: Sections 4 and 6, "The order of the constants"

**Object.** `NOTE-BEYOND-THE-ENERGY-EXPONENT.md` in the version that was audited (sha256 `fb70f96a95a70913e7ab37876f137ca3f30d1c3a4e736cd5666323499df49e1e`). [N] is `SECOND-PROOF-ALL-DIMENSIONS.md` in the version before its own audits (sha256 `79b8388501a432e5447449f42267b692971a96ed89801d9c9459791aff41ac32`), compared with its published corrected version. Audit of 31 December 2026.

**Taken as given.** The statements of [N]; from parts A and B the condition (H), Propositions 3.1 and 3.3, Lemmas 3.2 and 3.4, (3.12) and Proposition 5.1, exactly as stated. Where part C uses a *proof* of [N] under changed hypotheses, I checked that proof again. I did not look at other reports.

## 1. Verdict

**Part C as a whole: VALID WITH MINOR FIXES.** I found no gap and no false statement. The fixes complete the list of parameters in 4.1 and its summary in Section 8: conditions that are used later are missing there (F1 to F6), and one entry stands in a place that does not fit Proposition 3.1 (F7). No exponent and no estimate changes.

| Item | Verdict |
|---|---|
| 4.1 Parameters | VALID WITH MINOR FIXES (F1-F7) |
| 4.2 Classes and blocks: (4.1), (4.2a), (4.2b), number of blocks | VALID |
| 4.3 The sets, the exponents, the pigeonholing, (4.5a)-(4.5d), (4.6) | VALID |
| Lemma 4.2 | VALID |
| Lemma 4.3 | VALID WITH MINOR FIXES: (a), (d) VALID; (b) needs F2; (c) needs F1 (or a larger $`C_2`$) |
| Lemma 4.4 | VALID |
| Lemma 4.5 | VALID |
| Proposition 6.1 | VALID |
| Proposition 6.2 | VALID |
| Lemma 6.3 | VALID |
| Lemma 6.4 | VALID |
| Lemma 6.5 | VALID (second proof in 5.1) |
| Lemma 6.6 | VALID |
| Theorem 4.1 for the rank $`n`$, given Section 3, Proposition 5.1 and [N] | VALID WITH MINOR FIXES (only those of 4.1) |
| "The order of the constants" | VALID WITH MINOR FIXES (F3, F4, F7) |

## 2. Findings

F1 and F2 are real but minor omissions. F3 to F5 and F7 are editorial. F6 is trivial.

**F1. 4.1, last item, "then $`\delta`$".** No condition on the window parameter $`\delta`$ is stated, but two are used.

* [N, Proposition 5.1] (quoted in 5.1, 6.4, 6.5 and 7.2) assumes that $`\delta`$ is a power of 2 and $`\delta\le\delta_0`$, where $`\delta_0`$ depends on the ball $`𝒟_\iota`$. The same smallness gives [N, (5.5)] in Lemma 6.5.
* The proof of Lemma 4.3(c) is that of [N, Lemma 7.6]. It uses $`|D'\cdot g-a|\le2r`$ in every window to which the slab is assigned. A label in the slab and a point of the window differ by at most $`3\delta r`$ in each coordinate, so this sentence needs about $`3\sqrt n\,\delta\le1`$. This is correction [editor, B 2] of the published [N]. The lemma itself is not in danger: for every $`\delta\le1`$ one has $`|D'\cdot g-a|\le(1+4\sqrt n)r`$ in the window, and a larger $`C_2=C_2(n,H)`$ repairs the proof as well.

*Corrected text:* "then $`\delta`$, a power of 2 with $`\delta\le1/(4\sqrt n)`$, $`\delta\le\delta_0`$ of [N, Proposition 5.1] for all balls $`𝒟_\iota`$ of 3.5 in both cases, and so small that [N, (5.5)] holds in Lemma 6.5".

**F2. 4.1, $`\mu_*`$.** $`\mu_*`$ is tied to Lemma 4.3(c) only. Lemma 4.3(b) also applies [N, Lemma 3.3] (with $`A=1`$, weights $`\frac{1-\eta}{n-1}`$, $`N_m=𝐑e_m`$), so $`\mu`$ must be below that threshold too. ([N, 7.1] had "add $`A=1`$" for this reason.)
*Corrected text:* "$`\mu_*`$ is at most the thresholds of [N, Lemma 3.3] in both applications, Lemma 4.3(b) and Lemma 4.3(c); for (c) it includes the constant from passing to an orthonormal basis of $`\mathrm{span}(e_m,Be_l)`$".

**F3. 4.1, $`c_\zeta`$ is missing.** Of the two lists of parameters only the one in Section 8 contains it. It must satisfy $`c_\zeta\le\bar c`$ (Proposition 3.1, depends on $`L`$) and $`C_8c_\zeta^{1/2}\le\delta`$ (Lemma 6.5), and it must be small depending on $`b`$ and $`ℒ`$ (open directions in Lemma 5.2; for the rank $`n-1`$ also $`c_\zeta\le c_{ℒ}^2`$ in the proof of Proposition 7.3).
*Corrected text:* add "then $`c_\zeta`$, depending on all this" after $`\delta`$. There is no circle: $`\bar c`$ does not depend on $`\delta`$, and $`\delta`$ does not depend on $`c_\zeta`$.

**F4. 4.1 with 3.1 and 3.4, constants common to Case 1 and Case 2.** The kernel $`w_r`$ (exponent $`H_a`$) enters the definition of $`𝗑_m(r)`$, and one family $`U(\cdot;\mu)`$ is used throughout. So $`H_a,H,\mu`$ must be the same in both cases and for all index sets $`𝖭`$.
*Corrected text:* "$`H_a,H,G_0,L`$ are the maxima and $`\zeta,\mu_1,\bar c`$ the minima over both cases and all $`𝖭`$; $`ℒ`$ is the union of the lists for this $`\zeta`$". Every condition is monotone, so this is harmless.

**F5. 4.1, $`\kappa_1`$ and $`\kappa_2`$.** "Small" should be explicit once: $`\kappa_1\le b^2/16`$ ([N, Lemma 2.5(c)], used for [N, (5.1)] in 6.4 and in Lemmas 6.5 and 6.6), $`\kappa_2\le\kappa_1\le\frac1{4(n-1)}`$ (absorption in Lemma 4.3(d)), and the smallness in (5.4).

**F6. Trivial points.** (i) State $`\kappa<\frac12`$, so that $`s<r_{max}`$ and the successor of $`r_{𝗍}=s`$ exists. (ii) In Lemma 6.4(a) the spectrum satisfies $`|w|\le Cr_b^2`$ and $`|g|\le2\kappa`$ instead of $`|w|\le s^2`$ and $`|g|\le\kappa`$. So the constant in the analogue of [N, (3.2)] changes, and $`c_1`$ must allow $`2\kappa`$.

**F7. 4.1 and Section 8, the place of $`ℒ`$.** By its statement, Proposition 3.1 allows $`ℒ`$ to depend on $`H_a`$ and $`H`$. But both lists of parameters name $`ℒ`$ before $`H`$. There is no circle: $`G_0`$ depends on $`n,N,w,q`$ only ([N, Lemma 4.3]), so $`N_1`$ and $`H`$ do not depend on $`ℒ`$. In fact, by part (a) of its proof, $`ℒ`$ is the list of [N, Corollary 4.8] for $`C_0(n)`$ and $`\zeta`$, and does not depend on $`H_a,H`$ at all.
*Corrected text:* in both lists "$`H_a,\zeta,G_0,N_1,H`$, then the list $`ℒ`$"; or in Proposition 3.1 "$`ℒ`$ depends on $`n,N,w,q,\zeta`$ only".

*Remark, no change needed.* In the mean value of 6.4 the $`\varpi`$-terms cancel exactly. The error written as $`\bar C(\kappa_c+\varpi)`$ is $`\frac{\kappa_c}{n-1}+\frac{\varpi+n\delta_1c_3}{n-2}`$.

## 3. Line-by-line verification

### 4.1 Parameters

* $`q_1=(1-\eta)q_0<q'`$. In Case 1, $`(N-1)w=1-\eta<1`$ and $`1<Nw\le2`$. $`q'-1\ge\frac1n`$. $`\eta N_0\ge10n^2`$.
* $`c_A=\eta^4\ll\varepsilon_I=\eta^3\ll c_8=\eta^2\ll\eta\ll\delta_1c_3`$. $`J_0=2J+2P_0+2`$ is fixed before $`\eta`$. So the number of partial sums ($`\alpha^{2J_0\eta^3}`$) and the loss in the pigeonholing ($`\alpha^{3nJ_0\eta^3}`$) are $`\alpha^{O(\eta^2)}`$.

### 4.2 Classes and blocks

* (4.2a): for $`\nu\ge2`$ the caps have $`r^{\nu-1}>r`$, so [N, (7.2)] gives mass $`<\beta_{\nu-1}=\alpha^{-𝖬}`$; $`\nu=1`$ is trivial. (4.2b): the labels lie in the slabs used for $`\nu`$, at most $`1/\beta_\nu=\alpha^{𝖬+\eta}`$ of them.
* Blocks: a block that cannot be prolonged has mass $`\ge c\,\alpha^{-\varepsilon_I}`$ in $`\{r_-<r^\nu\le2r_+\}`$ for some $`(m,D,\nu)`$, and the intervals $`(r_-,2r_+]`$ are disjoint. So there are at most $`1+C\alpha^{\varepsilon_I}`$ blocks. The number of scales, hence $`\rho`$, does not enter.
* For each $`(D,\nu)`$ a cap has one removal scale, so it lies in at most $`(d_0+n)N_0`$ sets $`Ch_{m,I}`$.

### 4.3 Sets and exponents

* $`|𝒩_1|`$: the exponent is $`\le-2q_0-2c_A`$ if $`\eta<\frac{q'-1}{4+2q'}`$. The energies of all intersections of sets $`Ch`$ sum to at most $`CE`$. $`|𝒩_2|`$: $`2J_0\eta^3`$ is small against $`q'\eta^2`$.
* Enlargement: $`|F_m(x')|\ge\alpha^{1-c_A}-C\alpha^{1+c_8/2-c_8}\ge\frac12\alpha^{1-c_A}`$, because $`c_A<c_8/2`$. $`|𝒰|\ge\frac14\alpha^{-2q_0-c_A}E`$.
* $`𝖼(r_{max},x)=O(\eta)`$ and $`𝖼(r/2,x)\le𝖼(r,x)+C/\log\alpha`$, so $`r_{𝗍}(x)`$ and its successor are well defined.
* Inclusion-exclusion: $`2^{J_0}8^{-J_0-1}\le\frac18`$. $`|Z_r|\le C\alpha^{-4nJ_0\varepsilon_I}|𝒰_2|`$. Both are correct.
* (4.5a)-(4.5d) follow, also with the cut-offs $`10`$ and $`10n^2`$ in the definitions of $`𝖼`$ and $`𝗑_m`$. (4.6) follows from (4.1) and the removal of $`Ch`$ for the genuine blocks.

### Lemma 4.2

* The left side is $`(n-1)d-a'-g`$. $`Z`$ lies in the span of $`e_l`$ and $`a'`$ vectors $`e_j`$. If $`d=a'+1`$, then $`e_l\in Z\cap e_m^\perp`$ but $`e_l\notin E_m`$, since $`e_l\cdot Be_l>0`$; so $`g\ge1`$. The factor $`1-\eta`$ gives the strict inequality [N, (3.3)].
* The set of pairs $`(𝐯,B)`$ is compact ($`C_j=0`$ is allowed). $`N_m`$ depends continuously on $`B`$, because $`e_l\cdot e_m=0`$ and $`e_l\cdot Be_l\ge b/4`$. So [N, Lemma 3.6] applies.

### Lemmas 4.3-4.5

* **4.3(a)** gives $`𝖼-q'𝗑_m\le2(q_0-q')+O(\eta^2)`$. **(b)** gives $`𝖼\ge\frac{1-\eta}{n-1}𝖷-O(\eta)`$.
* **4.3(c).** For $`v=\sum_{𝗌}|\hat U_{𝗌}|^2`$ one has $`W_r*v\le CW_r*u_m`$. The derivative along $`e_m`$ has the required form because $`\hat U_{𝗌}=U(G')`$ with a wave $`G'`$ of index $`m`$. The derivative along $`Be_l`$ is $`BD'\cdot\nabla v`$ (at most $`Crv`$) plus $`B(e_l-D')\cdot\nabla v`$ (coefficient at most $`b^{-1}\kappa_2`$). On $`𝒰_2`$, $`v\ge N_{𝗌}^{-1}u_m`$. The result is $`𝖼\ge𝗉(𝖷_l-𝖬_{ml})-O(\eta)`$, as claimed. No lower bound for $`C_m`$ is used.
* **4.3(d).** For the difference $`x`$ of two labels, $`|x|\le2\sum_{l\ne m}|x_l|\le2(n-1)(2r+\kappa_2|x|)`$. This bounds the number of windows, and the Cauchy-Schwarz inequality gives the claim.
* **4.4.** $`𝖽\le\frac{n-1}{n-2}\delta_1c_3+O(\eta)\le2\delta_1c_3+O(\eta)`$. The sum formula has the error $`(n-1)|𝖽|`$.
* **4.5.** All thresholds are $`\le q_0\le\frac32<2-O(\eta)\le𝖼(s)`$. (b) combines 4.3(a), (d) at $`r_{𝗍}`$ with (4.6).

### 6.1 Reduction

* If $`\bar r_k`$ is not closing, then $`\sum_{l\ne m}𝖬_{ml}(\bar r_k)\le(1+4n\delta_1)c_3+O(\eta)\le\frac32c_3`$, so $`𝖼(r_k)\le\frac94c_3+O(\eta)<4c_3`$.
* (6.1): the error is $`(2n+2n+2n)\delta_1c_3`$. (6.2) needs $`12n\delta_1\le\frac1J`$. $`𝖦_l(r_1)\le\frac{2c_3}J`$ needs $`9n\delta_1\le\frac1J`$. The choice of $`k_0`$ needs $`J>16n`$ and $`\delta_1<\frac1{144n}`$. The index $`l`$ exists because $`\sum_l𝖦_l(r_J)\ge\frac12c_3`$.
* **"$`J\delta_1`$ small" and "$`\delta_1=\frac1{\bar CJ}`$" are consistent.** Proposition 6.2 holds with the constant $`9n`$, which does not depend on $`J`$ or $`\delta_1`$. The contradiction needs $`9nJ\delta_1<\frac1{4n}`$, that is $`\bar C>36n^2`$.

### 6.2 The pruned wave, Lemma 6.3

* The two small exponents: $`\kappa_c=\frac{4nc_3}J`$ beats the growth $`𝖬^b-𝖬^a\le\frac{3nc_3}J`$; $`\varpi=8n\delta_1c_3`$ beats the rigidity error $`n\delta_1c_3`$. Since $`\delta_1=\frac1{\bar CJ}`$, $`\varpi`$ is the smaller one, and both are $`O(c_3/J)`$, small against $`\frac{c_3}{9n}`$.
* (6.4): the exponent is $`\le2-\frac{nc_3}J+n\delta_1c_3+O(\eta)`$. (6.5): a nonzero $`G_q`$ forces a window $`h`$ that is not crowded with $`|q-h|_\infty\le2r_a`$. (6.6): (H) for the wave $`G^{(2)}`$ of mass $`\alpha^{-\varpi/4+O(\eta)}`$.
* (6.7), parts 1 to 3: reproducing kernel of the $`q`$-plank; $`\rho_q(y+z)\le\rho_q(y)\rho_q(z)`$; Young's inequality and (H). Part 4 needs the *enriched* function $`U_q`$, and the text uses it. The proof of [N, Lemma 5.3] applies with $`R=r_b`$, $`C_i=1`$: the spectrum of $`U_q^\omega`$ lies in a ball of radius $`Cr_b`$, the shift in $`v`$ is at most $`|v|s^2/r_b^2\le|v|`$, and $`𝖺`$ is a function of $`(g-q)/r_b`$ with bounded derivatives, since $`r_b\le r_a`$.
* **6.3(a).** If $`H_q=𝗁\,\alpha^\varpi\Lambda_b`$, $`𝗁>1`$, then $`c_q\le C/𝗁`$ and $`|\Gamma_q|^2\le C𝗁^{-1}\alpha^\varpi\Lambda_bm_q`$. **(b)** The square of the sum over $`q`$ has the exponents $`\le0`$, $`2-3n\delta_1c_3`$ and $`2-n\delta_1c_3`$ (up to $`O(\eta)`$) in the three parts. All are below $`2-4c_A`$.

### 6.3 $`G^\flat`$ is not a wave: each property used is proved

* *Spectrum and (3.2).* $`w(z)=w(z_1)+𝐧_q\cdot\zeta+2(g(z_1)-q)\cdot\zeta+\zeta^TB\zeta=O(r_b^2)`$. Then (3.2) follows from the exact identities [N, (2.2)] and integration by parts in $`v`$, with the error $`r_b^2J`$, $`r_b^2\le r_b`$.
* *6.4(b).* The weighted Plancherel bound for the multipliers is uniform in $`\omega`$. The integral in $`v`$ converges because $`\beta(v)(1+|v|)^{2n}\le C(1+|v|)^{-2}`$; the sum over the words converges for $`\kappa\le c_1\mu`$. The almost orthogonality uses only that $`g`$ is a Lipschitz function of $`z`$.
* *6.4(c), lower bound at $`r_a`$.* (5.2) needs only $`|w|\le Cr_a^2`$ and $`C_i=1`$; the number of windows is $`\le\alpha^{𝖬^a+O(\eta)}`$.
* *Lemma 6.5.* [N, (5.5)] holds for the labels in $`𝔔`$, because $`|g-q|\le Cr_b`$ on the spectrum of $`\Gamma_q`$ and $`C_8r_b\le\delta R`$. The tree and [N, Lemma 5.2] use only (5.5), the measures $`𝔪,𝔢`$ and (6.8). The kernel $`K_A`$ is justified by $`|w-w'|\le Cr_b^2\le CR^2`$. Crowding enters once, in the bound of $`|U_h^\flat|^2`$ by $`C\alpha^{\kappa_c}`$ labels; this is allowed because $`\delta R\le r_a`$. The sum over all $`R\le r_a`$ is $`\sum_A𝔢(A_-)\le C𝔢(𝐑^n)`$. The layers cost $`\log^2(2/\beta)`$.

### 6.4 Condition (3.10)

* Taking $`j(t,x,B)`$ as the index with the smallest $`𝗉_m+𝗊_m`$ is legitimate: Lemma 3.4 needs only a measurable $`j`$, and each term is then at most the supremum of the minimum.
* The coefficients of $`\kappa_m`$ are $`\frac\eta{n-2}-\frac{\eta^4}{n-1}`$ and $`\frac2{n-1}-w`$. Both are positive for $`n\ge4`$. Lemma 3.2(b) bounds $`\kappa_m`$ from above, and this is the only side needed.
* Exact form of (3.10), up to $`O(\eta)`$:
```math
\frac{𝖦_l(r_a)}{n-2}\le\frac{\sum_{m\ne l}𝖬_{ml}(r_a)}{(n-1)(n-2)}+\frac{2-q_0}{n-1}𝖬_{il}(r_a)-\frac{\kappa_c}{n-1}-\frac{\varpi+n\delta_1c_3}{n-2}.
```
By Lemma 4.3(c) it holds if $`\frac{2-q_0}{n-1}\cdot\frac{c_3}{9n}`$ exceeds the errors. For large $`\bar C`$ this is $`J>(1+o(1))\frac{36n^2}{2-q_0}`$. So $`J(n)`$ exists and depends on $`n`$ only.
* The hypotheses (3.7)-(3.9) of Proposition 3.3 hold for $`𝒰''`$ and $`u^\flat`$ as claimed. The conclusion is $`𝖦_l(r_b)-𝖦_l(r_a)\le9n\delta_1c_3+O(\eta)`$.
* Sanity check: the gain $`\frac{2-q_0}{n-1}`$ vanishes exactly for $`n=3`$, where $`q_0=2`$ is the critical exponent and a gain would be false.

### 6.5 Lemma 6.6 and the end of the proof

* (3.10) follows from (4.8) with the surplus $`\frac{\delta_1c_3}{(n-1)(n-2)}`$, which dominates $`O(\eta)`$. Then $`y_m\le\frac{𝖼(r)}{q'}+\bar Cc_3<9`$ for small $`c_3`$, so $`y_m=𝗑_m(r)`$. $`C_6`$ depends on $`n`$ only, not on $`b,J,\delta_1,c_3`$.
* $`r_*`$ is $`r_{𝗍}`$ or $`\bar r_{𝗍}`$ with $`𝗍\le c_3<q_0/P_0`$, so $`r_*\ge r_{𝗍}`$ for $`𝗍=q_0/P_0`$. (S1) gives $`i\ne l`$ with $`C_i=1`$. All hypotheses of Proposition 5.1 are met exactly as stated.

### The order of the constants

* *Rank $`n`$:* no circle. $`ℒ`$ does not depend on $`L`$, and $`H`$ does not depend on $`ℒ`$ (F7); $`\mu_*`$ and $`\kappa_2`$ come after $`H`$ and before $`L`$; $`J,\delta_1`$ depend on $`n`$ only and come before $`\eta`$; $`C_6`$ comes before $`c_3`$.
* *Rank $`n-1`$:* no circle. $`b^+`$, $`c_A^+`$, $`𝒬^+`$, $`\epsilon`$, $`c_V`$ do not depend on $`c_3`$ or $`\eta`$. $`\eta`$ must also satisfy $`\eta^4\le\min(c_V,\frac12c_A^+)`$, which its place at the end of the list allows.
* *Theorem 2:* $`K'`$ does not depend on $`\Lambda`$ (Lemma 2.1), and $`\alpha_0`$ comes after $`K'`$. Correct.

## 4. Proofs of [N] used with changed hypotheses

| Place | What changes | Result |
|---|---|---|
| 6.4 and Lemma 6.6: [N, Proposition 5.1] | (H) with $`q'`$, $`K'`$ for (2.3) | Works. The exponent enters only through (2.3) and $`1<q<2`$. |
| 4.3(b), (c): [N, Lemmas 3.3, 3.6, 7.3, 7.6] | $`N_m`$ of dimension 2, weights $`\frac{1-\eta}{n-2}`$, one family of slabs | Works, with F1 and F2. |
| 4.3(d): [N, Lemma 7.4] | $`C_m=1`$ instead of "tight" | Works. |
| 4.2: [N, 7.2] | more directions, two bounds $`\kappa_1,\kappa_2`$ for their deviation | Works. |
| (6.7): [N, Lemma 5.3] | $`R=r_b`$, extra factor $`𝖺(g)`$ | Works. |
| Lemma 6.4: [N, (3.2), Lemma 3.4] | $`r_b^2`$ for $`\varepsilon s^2`$, not a wave | Works (F6). |
| Lemma 6.5: [N, 5.2-5.6] | measures $`𝔪,𝔢`$ on $`r_b𝐙^n`$ | Works. |

Corrections of the published [N]: B 2 concerns the quoted proof of Lemma 4.3(c) (F1). A 2 (one threshold $`\mu_0`$) enters only through $`\mu_1`$ in Proposition 3.1. B 1 (labels may depend on the wave) is consistent with part C. B 5 (functions not identically 0) is satisfied, since $`|G_m|\ge c\,\alpha^{1-c_A}`$ on $`𝒰_2`$. A 1 is internal to [N].

## 5. Second derivations

### 5.1 Lemma 6.5 without tree, colours and layers

This proves the lemma with $`2\kappa_c`$ in the place of $`\kappa_c`$. That is enough for 6.4, where $`\frac{\kappa_c}{n-1}`$ becomes $`\frac{2\kappa_c}{n-1}`$.

Fix $`R\inℛ_\varrho`$ with $`t_b^{-1/2}\le R\le r_a`$, and windows $`h\in\delta R𝐙^n`$. Let $`Q_h=\{q\in𝔔:|q-h|_\infty\le2\delta R\}`$. For a pair $`𝗉=(h,h')\in𝒫_R`$ put $`Y_{𝗉}=𝔪(Q_h)+𝔪(Q_{h'})`$ and $`𝐧_{𝗉}=e_i+2h`$.

1. *Kernel.* For a frequency $`\zeta=z-z'\in R𝒟`$ of the pair, $`|𝐧_{𝗉}\cdot\zeta|=|(2h-g-g')\cdot\zeta+w-w'|\le CR^2`$. So the pair contributes $`K_{𝗉}*d_{𝗉}`$ with $`d_{𝗉}=\langle U_h^\flat,U_{h'}^\flat\rangle`$ and $`\hat K_{𝗉}(\zeta)=\hat M(\zeta/R)\,\psi(𝐧_{𝗉}\cdot\zeta/R^2)`$.
2. *Overlap.* Let $`\hat K_{𝗉}(\zeta)\ne0`$ and $`D=\zeta/R`$. Then $`|D_i+2h\cdot D|\le CR`$, so all labels of $`h`$ and $`h'`$ lie in the slab $`\{g:|2D\cdot g+D_i|\le C_*R\}`$. Each $`q`$ lies in at most $`C`$ windows and each window in at most $`C`$ pairs. As $`R\le r_a`$, (6.8) gives $`\sum Y_{𝗉}\le C\beta`$ for these pairs.
3. *Cauchy-Schwarz at each frequency, and Plancherel:*
```math
\int|M_R*u^\flat|^2\le C\beta\sum_{𝗉}Y_{𝗉}^{-1}\int|U_h^\flat|^2|U_{h'}^\flat|^2 .
```
4. *Crowding.* A window has at most $`C\alpha^{\kappa_c}`$ labels. So $`\sup|U_h^\flat|^2\le C\alpha^{\kappa_c+\varpi}\Lambda_bY_{𝗉}`$ by Lemma 6.4(b), and $`\int|U_{h'}^\flat|^2\le C𝔢(Q_{h'})`$.
5. *Sum over $`R`$.* A given $`q\in Q_{h'}`$ occurs at the scale $`R`$ only if there is $`q''\in𝔔`$ with $`cR\le|q-q''|\le CR`$ ([N, (5.5)]). Since $`R\le r_a`$, there are at most $`C\alpha^{\kappa_c}`$ such $`q''`$ by (6.5), and each serves at most $`C`$ scales. (This argument is needed: the number of scales between $`r_b`$ and $`r_a`$ is not bounded by $`\alpha^{O(\eta)}`$.)

In total
```math
\sum_R\int|M_R*u^\flat|^2\le C\beta\,\alpha^{2\kappa_c+\varpi}\Lambda_b\,𝔢(𝐑^n)\le\alpha^{-𝖬_{il}(r_a)+2\kappa_c+2\varpi+O(\eta)}\Lambda_b^{2-q'}E .
```
This derivation is complete and independent of [N, 5.3-5.6].

### 5.2 (3.10) with general weights

Let $`b_m`$ be the part of $`𝗉_m+𝗊_m`$ without the $`\kappa`$'s. The $`\kappa_m`$ are bounded only from above. By the minimax theorem the supremum over the $`\kappa`$'s of $`\min_m(𝗉_m+𝗊_m)`$ is, up to $`O(\eta)`$, the minimum of $`\sum\theta_mb_m`$ over weights $`\theta_m\ge0`$ with sum 1, $`\theta_mq'\ge w`$ $`(m\ne i)`$ and $`2\theta_i\ge w`$.

* Equal weights are admissible. The two inequalities are exactly the positivity of the coefficients in the text. So the bound of the text is correct.
* The $`n-2`$ conditions for $`m\ne i`$ give $`\theta_i\le\frac1{n-1}+O(\eta)`$. So equal weights give $`𝖬_{il}`$ the largest admissible coefficient.
* Only for equal weights do all terms with $`𝗑_m(r_b)`$ cancel. That is why (3.10) becomes a condition at the scale $`r_a`$ alone, where Lemma 4.3(c) can be used.

A linear programme for the original minimum, without the mean value, gives the same defect (Section 7).

## 6. Examples

Write $`r=\alpha^{-\rho}`$ and $`q_c=\frac{n+1}{n-1}`$. No inequality of Sections 4 and 6 is violated by any example.

* **All caps equal, focused at one point.** $`𝗑_m=(n-1)\rho`$, $`𝖼=n\rho`$, $`𝖬_{ml}=𝖦_l=\rho`$, $`𝖽=0`$. Lemma 4.3(b), (c), (d) are equalities; every scale is rigid, none is closing. At the focus $`H_q=\Lambda_b`$, so nothing is pruned there. $`𝖦_l`$ grows with $`\rho`$, against Proposition 6.2. This is no contradiction, because here $`E/|𝒰|=\alpha^{2q_c}`$ with $`q_c>q_0`$, so (4.5a) and (3.10) fail, as they must.
* **Caps on a lower dimensional set.** Let the frequencies of wave $`j`$ fill, to leading order, a subspace $`Z_j\subset e_j^\perp`$. Then $`𝗑_j=\rho\dim Z_j`$, $`𝖼=\rho\dim\sum Z_j`$, and $`𝖬_{jl}`$ is $`0`$ or $`\rho`$. Lemma 4.3(c) becomes the dimension inequality of Lemma 4.2. Tested exactly, see Section 7.
* **Product (Cantor type) label sets.** With $`M(\rho)=\sum_l\mu_l(\rho)`$, $`M^a=M(\rho_a)`$, $`M^b=M(\rho_b)`$, Lemma 6.5 reduces for $`\rho_a\le\rho\le\rho_b`$, $`\rho\le\tau\le2\rho`$ to $`2(M^b-M(\rho))-M(\tau-\rho)+(n-1)\rho+\tau\le-\mu_l(\rho_a)+M^b-M^a+(n+1)\rho_b`$. This is true, because $`M`$ has slope $`\le n-1`$ and $`\mu_l`$ slope $`\le1`$. Equality occurs for $`\rho=\tau=\rho_a=\rho_b`$, $`\mu_l(\rho_a)=\rho_a`$.
* **Periodic focusing with spacing $`\sigma`$.** For $`\sigma^2\le r\le\sigma`$, $`𝗑_m=2`$ and $`𝖼`$ runs from $`\frac{2n}{n-1}`$ to $`2q_c`$. (b), (c), (d) are equalities at $`r=\sigma`$. (a), written with the true exponent of $`E/|𝒰|`$, is an equality for $`r\le\sigma^2`$.
* **Random signs.** Near a point with $`|F_m|=\alpha`$: $`𝗑_m=\min((n-1)\rho,2)`$, $`𝖼=\min(n\rho,10)`$. (b), (c), (d) hold. $`E/|𝒰|`$ exceeds every fixed power of $`\alpha`$, so the assumption of the proof by contradiction fails.
* **Random signs between coherent blocks of size $`r_1=\alpha^{-\rho_1}`$.** $`𝖼=𝗑_m=0`$ for $`r\ge r_1`$ and $`𝖬_{ml}(r_1)=\rho_1`$, so $`r_1`$ is closing for every $`l`$. Here $`E/|𝒰|=\alpha^{2q_c+\rho_1}`$, and (3.10) in Lemma 6.6 would need $`2q_c+\rho_1-2q_0\le\frac{\rho_1}{n-2}`$. This is false, so there is no contradiction.
* **Far index, $`C_m\to0`$.** Caps of wave $`m`$ whose frequencies differ, to leading order, only along $`𝐯`$ (so their labels differ by $`O(C_m)`$ only), with single caps in the other waves: $`𝗑_m=𝖼=\rho`$, $`𝖬_{ml}=0`$, $`𝖦_l=-(n-3)\rho`$. If the frequencies of wave $`m`$ are orthogonal to $`Be_l`$ and the other waves focus fully: $`𝗑_m=(n-2)\rho`$, $`𝖼=n\rho`$, $`𝖬_{ml}=0=𝖦_l`$, equality in (c).

## 7. Machine checks

Numerical evidence is not proof. The scripts are in `checks-beyond-energy-exponent/audit-c`, some with their output (`.txt`).

* **Lemma 4.2** (`test_lemma42.py`, exact arithmetic). For $`n=4,5,6,7`$: 47802, 35899, 17960, 7186 subspaces, **0 violations** of the dimension inequality, equality in 12606, 7008, 2793, 899 cases. With $`N_m=𝐑e_m`$ instead of $`\mathrm{span}(e_m,Be_l)`$ it fails in 9654, 5559, 2194, 699 cases. So the second direction is needed.
* **The matrix $`A`$ of Lemma 4.2** (`test_matrixA.py`, floating point). It exists in all 150 random and extreme cases for each $`n=4,5,6`$ and $`\eta=0.1,\,0.02`$ ($`b=0.2`$).
* **Lower dimensional examples** (`test_subspace_examples.py`, exact modulo a large prime). 60000 examples for $`n=4,\dots,7`$. Lemma 4.3(b), (c), (d) were tested 60000, 1260000 and 156102 times: **0 violations**, many equalities.
* **Linear algebra of the exponents** (`check_exponents.py`, symbolic and linear programming, $`n=4,\dots,7`$). Confirmed: the mean value, the signs of the coefficients of $`\kappa_m`$, the cancellation of $`\varpi`$, the constants in (6.1)-(6.3) and in Lemma 4.4. In Lemma 6.6 the supremum of $`(q_0y_m-𝖼)/c_3`$ is finite and independent of $`c_3`$.
* **(3.10) without the mean value** (`check_minmax.py`, linear programming over all $`\kappa_m`$ and all exponents allowed by Section 4). In 6.4 the largest defect equals the value of the exact form above, up to rounding, in all 16 tested cases. It is positive for small $`J`$ and negative for large $`J`$. The sign change lies between the tested values around $`\frac{36n^2}{2-q_0}=1152,\,1350,\,1728,\,2205`$, as predicted. In Lemma 6.6 it equals $`-\frac{\delta_1c_3}{(n-1)(n-2)}`$.
* **Focusing with product label sets** (`test_flow_examples.py`). With the true energy, (3.10) is never satisfied. This agrees with Section 6 but tests nothing more.
* **The pruned wave** (`sim_pruned.py`, floating point, one wave, $`n=2`$, $`s=\frac18,\frac1{16},\frac1{32}`$; focused, random signs, Cantor set, cluster; $`\alpha^\varpi`$ replaced by 100). In all 24 runs the constant in the first part of (6.7) is between 2.0 and 3.4 and the one in the fourth part between 0.7 and 3.1. With $`|G|^2`$ in the place of $`|U|^2`$ the fourth part needs a constant up to about 30, so the enrichment is really used. The bounds of Lemmas 6.3(a), 6.4(b), 6.5 hold with much room, and $`G^\flat`$ keeps 96 to 100 percent of $`G`$ at the points of the level set.

## 8. Limits

* Section 3, Proposition 5.1, Section 7 and the statements of [N] were not audited here. If one of them fails, the proof of Theorem 2 fails with it. The proof for the rank $`n`$ depends on Section 3, Proposition 5.1 and [N].
* The machine tests cover linear algebra, exponents, and one low dimensional model of the pruned wave. They do not test the flow of Section 3.
* The numerical remark in Section 8 of the text ($`n=4`$, $`q\ge1.62`$) was not checked. No proof depends on it.
