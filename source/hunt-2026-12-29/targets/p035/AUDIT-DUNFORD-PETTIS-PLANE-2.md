*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-LAW-FOR-RARE-LABELS.md` (main weight on § 7 to § 9), and its use in the audited version of `NOTE-DUNFORD-PETTIS-PLANE.md`. The findings F1 and F2 are carried out in the published version, with the texts of this report. Section 11 contains second derivations of Lemma G9(iii) and of the energy identity (in the mass coordinate) and of the limit in § 8. The statements of [V] and [BOX] are taken as given; `AUDIT-PLANE-UNIFORM-MODULI-1.md`, `AUDIT-PLANE-UNIFORM-MODULI-2.md` and `AUDIT-PLANE-UNIFORM-MODULI-3.md` are about these two texts. sha256 of the original report: 17d363329f2e522aef612cf8291606b8f5caeb5d67c755f765786ed736007a65.*

# Audit of [G] = `NOTE-LAW-FOR-RARE-LABELS.md` and of its use in [Q] = `NOTE-DUNFORD-PETTIS-PLANE.md` (part 2 of 6)

31 December 2026. The auditor is an AI agent outside the author's team. I have not looked at any other report on [G] or [Q]; the only text about them that I read is a list of corrections that the authors had made before (items with the letters G and Q, called "known corrections" below). (Earlier I audited Part 5 of [V] and [BOX]; that report is `AUDIT-PLANE-UNIFORM-MODULI-3.md`.)

**Object.** The audited versions of [G] (sha256 ed39939d…) and of [Q] (sha256 f7fb7551…), the list of corrections, and as background the audited versions of [V] = `NOTE-FLOWS-ARBITRARY-SLICES.md`, [BOX] = `NOTE-LAW-IN-A-BOX.md`, [R] = `NOTE-REDUCTION-TO-ARCS.md` and [P] = `NOTE-PLANE-UNIFORM-MODULI.md`. All hashes agree with the numbers that were given to me.

**My part.** [G], Sections 7–9 line by line; Sections 0, 1, 2, 10, 11; Sections 3–6 as second reader; the interface with [Q] (S.0, 4.2, (n4) in S.5, (2.5)). The statements of [V] and [BOX] are taken as given. At every quoted place I checked what the statement there says and whether its hypotheses hold.

Notation as in [G]. $`𝔼^\circ`$ is the expectation under $`i_m=l_m`$ ($`m\in𝒮`$), $`\bar\eta=\sum_m\eta_m^{1/2}`$. $`C`$ depends only on $`𝗌`$.

## 1. Result

**Given [V] and [BOX], Proposition G and Lemma G1 are proved as stated. I found no gap and no error in a proof.** The constants depend only on $`𝗌`$, so they are absolute in the case $`𝗌=1`$ that [Q] uses. What [Q] takes from [G] is what [G] proves, and the hypotheses are satisfied there.

There are two findings (Section 2). Both are editorial: no lemma, no proposition and no proof needs a change. For the two most critical steps, the slope estimate with a clock that depends on $`J`$ and the limit in § 8, I give second derivations (Section 11). They confirm the text.

| Item | Verdict |
|---|---|
| § 2.1 (scaling, auxiliary strands), § 2.2, (G.5) | VALID |
| Lemma G2 | VALID |
| Lemma G3 | VALID |
| Lemma G4 (a)–(c) | VALID |
| Lemma G5 (i)–(iv) | VALID |
| Lemma G6 and the law (G.13) | VALID |
| Lemma G7 (i)–(iii) | VALID |
| Proposition G8 (a), (b) | VALID |
| Lemma G9 (i)–(iii) | VALID |
| Proposition G10 | VALID |
| § 8: (G.24)–(G.26) and the limit | VALID |
| **Proposition G**: (W0), (W1), (W2), (W3) | **VALID** |
| **Lemma G1** | **VALID** |
| § 10, Remarks 1–5 | VALID |
| Interface with [Q]: S.0, 4.2, (n4), (2.5) | VALID |
| **Part 2 as a whole** | **VALID** |

The data in § 0.1 and the tables in § 1 and § 11 contain no proofs. They are correct up to F1, F2 and the known corrections.

**Answers to five questions.**

* (a) The energy identity of [V] is true for every clock, because no clock occurs in it. The dependence on $`J`$ adds exactly one term, and Lemma G9 controls it. The sum over the labels is controlled by the weights $`\beta_m`$, and the factor $`\bar\eta^2c_1^2L\mu(𝒲)`$ is right (Section 4).
* (b) The limit is correct for all $`J`$ at the same time; (W2) holds for every $`t`$ and all $`y<y'`$; the normalization (W3) changes nothing in (W0)–(W2) (Section 5).
* (c) Lemma G1 is correct for rectangles and discs and under conditions on the other labels. The exponent $`\frac12`$ is optimal (Section 6).
* (d) All hypotheses hold in S.0 and 4.2 of [Q], $`\bar\eta`$ is $`\sum_k\eta_k^{1/2}`$, and (W0)–(W3) follow literally (Section 9).
* (e) Strands and a box which depend on all $`f_i`$, but not on $`J`$, are allowed (Section 9, F1).

## 2. Findings

**F1. [G], § 0.1, the sentence after the definition of $`f_J`$.** *Severity: editorial; no effect on any proof.*

The text says: "The box and the strands may depend on $`f_*`$, but not on $`J`$." In 4.2 of [Q] the box, the strands and their weights $`m_w=\Lambda(A)=ℙ(J')w_{J'}(A)`$ depend on *all* functions $`f_i`$ and on all probabilities. This is allowed: Proposition G is a statement for each fixed set of data, and (G.1) is a supremum over all functionals $`𝗎`$, so strands made from the $`f_i`$ cause no trouble (Section 9(e)). But the sentence can be read as if only a dependence on $`f_*`$ were allowed.

*Corrected text:* "The box, the strands and the measure $`\mu`$ may depend on $`f_*`$, on all the elements $`x_{m,i}`$ and on the distributions $`\pi_m`$, but not on the random $`J`$."

**F2. [G], § 11, the row "[BOX], Section 3".** *Severity: editorial; a wrong section number.*

The row lists "constant $`A+𝗇`$ of $`W_J`$". This constant does not occur in Section 3 of [BOX]. It occurs only in Section 4 of [BOX] (proof of (V3)), which [G] does not use. What $`\bar A+1+q`$ really replaces is $`A_\xi=A_2+𝗇`$ in [V], 18.3, and this is already listed in the row "18.3".

*Corrected text of the row:* "[BOX], Section 3 | $`𝔼_J`$ in the proof of (V2) | $`𝔼^\circ`$".

The known corrections G-1 to G-4 are right, and G-2 is sufficient: $`\Gamma`$ is needed for all times $`\ge n_1`$, and composition or the comparison with $`\hat B_J`$ gives it.

## 3. Quoted statements

Every quotation was opened. "Hypotheses" says why they hold here.

| Quoted | Used in [G] | What is needed, and hypotheses |
|---|---|---|
| [V] 2.1, (2.7a) | G6(iii) | Interior estimate for the linear equation of $`\bar Q_J`$; coefficients bounded, source $`NQ_J`$ with $`0\le Q_J\le\alpha`$. No derivative of the source is needed. |
| [V] Section 5 | G7(ii) | $`\Gamma\ge0`$, deterministic; long times by G-2. |
| [V] Lemma 9 (C1)–(C4) | G8 | Applied for each $`J`$: $`u,\chi,\chi_1^\circ`$ smooth for $`n\ge n_0`$, periodic, zero for $`s\ge S`$; $`\lvert u\rvert\le A_1`$. In (C4) the rate $`\kappa\Delta^\circ\le K_0=C(𝗌)`$. |
| [V] Lemma 10 | G8, Step 5 | Only for $`Q^\circ,Z^\circ,\bar Q^\circ,\Delta^\circ`$: $`Q^\circ,Z^\circ\ge0`$ smooth, $`ℛ[Q^\circ]=Z^\circ`$, $`\bar Q^\circ=Q^\circ`$ at $`n_1`$, $`\Delta^\circ\le C`$. So $`R_0^*`$ depends on $`𝗌`$, as [G] says. |
| [V] Theorem 7, Proposition 4, Lemmas 5, 6 | G8, Step 5 | The rate $`\kappa\Delta^\circ\le\kappa C_M\varphi_M`$, by (G.14) and (8.3). |
| [V] 8.1, (8.2), Lemma 11 | G6, G7, G9 | Linear in $`h`$. (8.2) for a function of several slopes, each with $`ℛ[\alpha g^{(m)}]=0`$ (also checked by computer algebra for test monomials). |
| [V] 9.2, 9.3, Lemma 13, 13.3 | § 4 | Of the registers only smoothness, $`0\le Q_J\le\bar Q_J\le\alpha`$, (8.5) and $`\Delta_J\ge0`$. |
| [V] (10.1), proof of Proposition 14 | G8 | See Section 8. |
| [V] 13.1–13.3 | § 2, § 4 | $`\lvert𝐟'\rvert\le1`$, $`\lvert\partial_t𝐟\rvert\le1`$, which is (G.5). |
| [V] Section 14, Lemmas 17–20 | § 7 | They contain $`\lambda,𝗏,\alpha,G,\bar Q`$ only: deterministic. The *proof* of Lemma 20 is repeated for $`\bar\phi_J`$. |
| [V] (16.1), Proposition 21, Theorem 22 | G10 | An identity for every pair $`(u,F)`$ with (16.1); then $`\lvert\Theta\rvert\le\frac18`$ and the formula for $`𝖣_t𝖥`$. |
| [V] Proposition 23 | G10 | Two pointwise estimates of Step 1 (proved again with Lemma G2); Step 2 uses only (17.2). |
| [V] 18.1–18.5 | § 8 | A finite probability space with $`ℙ(J)>0`$; (18.1) replaced by (G.25). |
| [BOX] Sections 1–3 | § 2.1, § 8 | Scaling, auxiliary strands; (2.1)–(2.5); (3.1), continuity, (V2). |

The list "Not used" in § 1 is correct: Lemma 12, Lemma 15, 13.4 and Sections 11, 12, 19 of [V], and Proposition B and Section 4 of [BOX], are not used, not even tacitly.

## 4. Section 7: the slope along the strands (see (a) in Section 1)

**What changes because the clock depends on $`J`$.** The equation for $`\bar Q_J`$ and its initial condition at $`n_1`$ are linear, so $`Q_J=\frac12Q+𝖻\phi_J`$ and $`\bar Q_J=\frac12\bar Q+𝖻\bar\phi_J`$. As $`\alpha\hat p_J=\langle\xi_J,G\rangle`$, differentiation of $`𝖥=F-\alpha\hat p_J`$ gives
```math
𝖣_t𝖥=\Theta\,𝖣_tu+(\eta\Psi-\hat p_J)\dot\alpha+(\eta\Psi'-1)\bigl(\langle\xi_J,\dot G\rangle-\hat p_J\dot\alpha\bigr)+\tfrac\kappa4u(\dot Q+\dot{\bar Q})+\tfrac{\kappa𝖻}2u(\dot\phi_J+\dot{\bar\phi}_J).
```
So $`\frac{\kappa𝖻}2u(\dot\phi_J+\dot{\bar\phi}_J)`$ is the only additional term, as stated in [G].

**Is the energy identity true for this clock?** Yes. Proposition 21 is derived from (16.1), that is from $`T'=𝖥+u`$ and the equation for $`T`$; the clock does not occur in it. Theorem 22 needs only $`|\Theta|\le\frac18`$ and the formula above. Section 11 of [V] is not used. My own derivation is in Section 11(A).

**Lemma G9.** *(i)* In (G.21) the bracket is at most $`C`$ and at most $`2𝗌𝗍_0+3\sum_mz_m^2+6\sum_mz_m^2`$ at $`z=g_J`$. So the mean of its square is at most $`C\,𝔼_J(𝗍_0+\sum_m|g_J^{(m)}|)\le C(\bar\eta^2+\sum_m\eta_m)\le C\bar\eta^2`$. For the second part, $`𝖣_t`$ acts on every coordinate of $`G`$ separately, so (G.4) holds for $`v=\dot G`$ and gives $`𝔼_J(\sum_m|\dot G_J^{(m)}|)^2\le2\bar\eta^2|\dot G|^2`$. *The sum over the labels* is always controlled in this way, by $`\sum_m\beta_m^{-1}=\bar\eta^2`$. No power of $`q`$ appears.

*(ii)* $`𝔼_J`$ is a finite convex combination; average the linear equation and use the maximum principle with $`ℛ[\alpha]=0`$.

*(iii)* The point is that $`𝖣_t`$ does not commute with the equation; the commutator is the second-order term $`\frac32𝒟(𝗏'\bar\phi_J)`$ in (14.3) of [V]. The part $`𝖪_J'`$ of the solution that belongs to it satisfies $`\iint W(𝖪_J')^2\le\frac94\iint W|𝗏'|^2\bar\phi_J^2`$ for each $`J`$. The mean is small because $`𝔼_J\bar\phi_J^2\le C\,𝔼_J\bar\phi_J\le C\bar\eta^2`$ at *every* place. The initial value of $`𝔯_J`$ is right because $`\bar\phi_J=\phi_J`$ at $`n_1`$ for all $`(t,y)`$, so $`\dot{\bar\phi}_J=\dot\phi_J`$ there. The term at $`n_1`$ is covered by Lemma 19(i).

**Proposition G10.** The factor $`32=2\cdot16`$ is right. Off $`ℬ`$ the first two terms of $`𝒴^0_J`$ vanish, and $`|\dot Q+\dot{\bar Q}|\le4\Sigma`$. Lemma G2 holds for *every* event $`ℬ`$, also for one that depends on $`J`$ through $`u`$, because $`𝟏_{ℬ}`$ is dropped in the sum over the labels and kept only for the fixed coordinate $`a_*`$. This is the decisive place, and it is correct. $`ℰ=C(\bar\eta^2+𝔼_J|u|)`$ is deterministic, and $`\langleℰ\rangle_1\le C\bar\eta^2`$ by Proposition G8(a) with $`𝒮=\emptyset`$. In Step 2 of Proposition 23, Lemma 19(ii) is needed only for the old register $`\bar Q`$, which is why the two parts of the clock are treated separately.

**The factor $`\bar\eta^2c_1^2L\mu(𝒲)`$.** $`\Lambda\le2\mu^+(𝒲^+)=4\mu(𝒲)`$. Under the scaling of § 2.1, $`\frac d{dt}W_J(t,Y_w(t))`$ is $`c_1`$ times the derivative of the scaled function, and $`dt=L\,d\tilde t`$. This gives exactly $`c_1^2L`$. Slices and crossings are arbitrary, because the strands enter only through $`\lambda_0,𝗏_0`$.

## 5. Section 8: mollification and limit (see (b) in Section 1)

1. *Approximation.* $`f\mapsto f^\varepsilon`$ is linear and preserves both Lipschitz constants; (G.1) concerns the elements $`x_{m,i}`$ and is not touched. $`\Phi`$, $`𝗍_m`$, $`R_*`$ do not depend on $`\varepsilon`$.
2. *Order of the choices.* $`\varepsilon`$; then $`s_0`$, from $`\lambda_s`$, $`h_s`$, $`l`$ only, for all $`t`$ and the finitely many $`J`$ at once; then $`S`$, from $`\hat p_J`$ only; then the law. There is no circularity.
3. *The scale.* No good scale $`n_*`$ is chosen; the mean over $`[n_0,n_0+1]`$ is taken. (17.1) holds for every $`n_*\ge n_0`$, so it can be averaged.
4. *(G.25).* $`\frac d{dt}[T(t,Y_w^\varepsilon+z,n)]=𝖣_tT+(\dot Y_w^\varepsilon-𝗏)T'`$, $`|\dot Y^\varepsilon_w-𝗏|\le2`$, and $`\int\!\int\varrho_\varepsilon(z)g(Y_w^\varepsilon+z)\,dz\,d\mu^+\le\int\lambda_0g\le2\int\lambda_sg`$.
5. *(G.26).* Fubini's theorem over the cells, $`l\le\varepsilon`$ and $`l(z,n_0)\le2l(y_1,n_0)`$ (from $`e^{1/\sqrt3}<2`$). It is linear in the probability measure, so it holds for $`𝔼^\circ`$, for every $`t`$, and with the same constant for all conditions.
6. *All $`J`$ at the same time.* There are finitely many $`J`$ and countably many rational $`y`$, so one sequence $`\varepsilon_j`$ works for all $`J`$, and $`𝒲^0`$ is a finite intersection of sets of full measure. The bounds which give compactness contain $`1/ℙ(J)`$ and $`\bar A+1+q`$; they give only the *existence* of the limits.
7. *Construction of* $`U_J`$ (18.5). Let $`\tilde U_J(t,w)=f_J(t,Y_w(t))+\tilde T_J(t,w)`$. For a pair $`w,w'\in𝒲^0`$ the inequality $`|\tilde U_J(t,w)-\tilde U_J(t,w')|\le\bar A|Y_w(t)-Y_{w'}(t)|`$ holds for almost every $`t`$, hence for every $`t`$, because both sides are continuous in $`t`$. So no uncountable union of null sets occurs, and the essential infimum in 18.5 extends $`\tilde U_J`$ from the strands to an $`\bar A`$-Lipschitz function of $`y`$ for every $`t`$. This gives (W0), and absolute continuity for every $`w\in𝒲^0`$ and all $`J`$.
8. *Continuity.* The auxiliary strands $`Y\equiv z`$, $`|z-y|<\delta`$, give an upper limit $`\le2\bar A\delta`$.
9. *(W2).* Lower semicontinuity is applied to the difference at two fixed rational places, not to the oscillation. This gives $`𝔼^\circ|W_J(t,y)-W_J(t,y')|\le C\bar\eta^2|y-y'|`$ for almost every $`t`$, then for every $`t`$ and all $`y,y'`$ by continuity of $`W_J`$ in $`(t,y)`$. Then $`𝔼^\circ|\partial_yW_J(t,z)|\le C\bar\eta^2`$ for almost every $`z`$, and $`\mathop{\mathrm{osc}}\nolimits_{[y,y']}W_J(t,\cdot)\le\int_y^{y'}|\partial_yW_J|`$. The order of these steps is right. Neither $`ℙ(J)`$ nor the probability of the condition enters.
10. *(W3).* For each $`J`$ a number is subtracted that does not depend on $`(t,y)`$. This changes no difference and no derivative, so (W0)–(W2) are unchanged.

## 6. Section 9: Lemma G1 (see (c) in Section 1)

*Net.* A point of $`𝒢_{k+1}`$ has a neighbour in $`𝒢_k`$ at distances $`\le2^{-k-1}\rho`$ and $`\le2^{-k-1}R\rho`$, so the increment is at most $`2^{-k-1}(1+R)\rho\le2^{-k}R\rho`$. $`\#𝒢_{k+1}\le4^{k+2}`$. So $`𝔼_J𝗆_k\le R\rho\min\{2^{-k},16\cdot2^k\eta_m\}`$, and the sum over $`k`$ is at most $`CR\rho\,\eta_m^{1/2}`$. Only continuity and the two Lipschitz bounds are used, so functions which are only Lipschitz are allowed. If $`\eta_m>1`$, the trivial bound suffices. A disc of radius $`\rho`$ lies in the square of side $`2\rho`$.

*Conditions.* Only the law of $`i_m`$ is used, so the estimate holds under every condition on the other labels. Under a condition on $`i_m`$ itself it is false in general (one value of tiny probability may have oscillation $`\rho`$). [Q] never uses it in this way.

*A sharp example.* Divide $`[0,1]^2`$ into $`𝖭=n^2`$ squares, let $`f_i`$ be the distance to the complement of the inscribed disc of the $`i`$-th square, $`\pi(i)=1/𝖭`$. For all signs $`\sum_i\pm f_i`$ is 1-Lipschitz: a segment from one disc to another leaves the first and enters the second, so $`f_i(x)+f_j(x')\le|x-x'|`$. Hence $`\sum_i|𝗎(f_i)|\le1`$ and $`\eta=1/𝖭`$. But $`\mathrm{osc}\,f_i=\frac1{2n}=\frac12\eta^{1/2}`$ for every $`i`$. So the exponent $`\frac12`$ is optimal, and the example satisfies the lemma.

## 7. Sections 0, 1, 2, 10, 11

* **§ 0.** The statements agree with what is proved. The comments on what is *not* claimed (W1 under a condition, $`\sup_t`$ in (W2), more than $`𝗌`$ labels) are correct and important, and [Q] respects them. See F1.
* **§ 2.** (G.2) is Cauchy–Schwarz and arithmetic. In (G.4) $`2|v|^2=a_*^2+𝔼_J\sum_m\beta_ma_{m,i_m}^2`$. (G.5) uses (G.1) for the functionals $`x\mapsto(𝖫x)'(t,y)`$ and $`x\mapsto\partial_t𝖫x(t,y)`$, which have norm $`\le1`$. The normalization $`\sum_m\beta_m\eta_m=1`$ is what makes $`|𝐟'|\le1`$ independent of $`q`$.
* **§ 10.** Remark 1 is right: independence is used only in § 5 (the law of the other labels under the condition; $`𝗇_m`$ and $`i_m`$) and in the last sentence of Lemma G1. Remark 2 is averaging. Remark 4 follows from (3.1) of [BOX]. Remark 5: the example is the one above; the numerical statement about the two clocks agrees with my own independent test (Section 12). Remarks 3 and 6 are comments.
* **§ 1, § 11.** Checked row by row; correct up to F2 and G-3.

## 8. Second reading of Sections 3 to 6

**Lemma G4.** The layer-cake formula $`\int_0^\infty\min(𝗌,\#\{\varsigma_jr_j>u\})du`$ gives smoothness up to the boundary, since $`F(u/r_j)=1`$ for $`r_j\le u/2`$. (b): $`\varsigma_jr_j>2𝗍_0>\varsigma_i𝗍_0`$. (c): integration by parts in $`w`$; the mixed derivative vanishes unless $`\frac12<r_j/r_m<2`$.

**Lemma G5.** $`\sum_m|\partial_m\Phi|\le\frac14+4𝗌`$. (iii): if $`|z_m|\le𝗍_m`$, the term $`(\rho_m^0)''=2`$ suffices; otherwise $`\partial_m\Upsilon\ge1`$ by G4(b), because at $`z_{𝒮}`$ at most $`𝗌-1`$ other $`r_j`$ are not 0. (iv): for $`𝗇=0`$ the $`𝖧`$-terms are *equal*; for $`𝗇\ge1`$ use (G.10). The number $`𝗍_0`$, which depends on $`q`$ and on the $`\eta_m`$, enters no estimate except $`𝗍_0\le\bar\eta^2`$. Third derivatives of $`\Phi`$, which are large for small $`𝗍_0`$, are not used.

**Lemma G6 and the law.** $`\frac12+𝖻(2𝗌+1)=1`$. $`\Delta_J`$ has no bound uniform in $`q`$; I looked for a place where one is used tacitly and found none (it occurs only in the qualitative $`H^2`$-bound of Lemma 13).

**Lemma G7.** (i) $`𝗇_m`$ is independent of $`i_m`$; $`2+32\bar\eta^2\le34`$. (ii) $`\Gamma`$ does not depend on $`J`$. (iii) $`A-(𝗌+1)>1`$ and $`A-(𝗌+1)C_1=𝗌+2\ge1`$. The right side in (i) contains the slopes of the given labels, and exactly these are in $`Z^\circ`$ by G5(iii). This is where the new register is needed.

**Proposition G8.** This is the heart of [G]; I went through all five steps of Section 10 of [V] with the changes.
* (10.4) $`\to`$ (G.18) is an exact identity: $`\frac\Theta{1+\Theta}\kappa\Delta^\circ u-\frac\kappa{1+\Theta}(\Delta_J-\Delta^\circ)u-\kappa\Delta^\circ u=-\frac{\kappa\Delta_J}{1+\Theta}u`$.
* In (10.6), (C3) is applied for each $`J`$ to the function $`\chi_1^\circ-\kappa\Delta^\circ u`$. Then $`\kappa\,𝔼^\circ|c_*|\langle\Delta^\circ\rangle_1`$ can be formed, because $`\Delta^\circ`$ is deterministic.
* In (C4) the measure $`𝗐`$ belongs to the rate $`\kappa\Delta^\circ`$, so $`𝔼^\circ`$ can be taken under the integral.
* Result: $`ℳ\le C_M(\varepsilon_2/\kappa+\theta_0ℳ)`$, and $`ℳ<\infty`$ for fixed data.
* *Order of the constants:* $`𝗌`$; $`C_1`$, $`A`$; the constant in (G.14); $`R_0^*,R_0,R,M,C_M,\kappa_0`$; $`\kappa`$; $`K_1`$; then $`A_1=K_1A`$ and $`\varepsilon_2`$. No condition on $`\kappa,K_1`$ contains $`A`$, $`A_1`$ or $`\varepsilon_2`$. There is no circle.
* (b): off $`ℬ`$, $`𝖥=\frac\kappa2u(Q_J+\bar Q_J)`$; on $`ℬ`$ use (G.15).

## 9. Interface with [Q] (see (d), (e) in Section 1)

**(d) S.0.** Proposition G is applied with $`𝗌=1`$, $`f_*=0`$, $`c_1=1`$, $`L=10\ell`$, $`(𝒲,m)`$.

| Hypothesis of [G] | In S.0 |
|---|---|
| strands $`c_1`$-Lipschitz on all of $`I`$ | $`Y_w`$ is $`2\theta_0`$-Lipschitz and $`2\theta_0\le\frac1{50}\le1=c_1`$ |
| $`f^x`$ linear in $`x`$, $`\lVert x\rVert`$-Lipschitz in $`t`$ and in $`y`$ | $`f^x=x`$ in orthogonal coordinates, $`\lVert x\rVert`$-Lipschitz for the Euclidean metric |
| $`x_{m,i}`$ in the unit ball, 0 allowed, $`\pi_m(i)>0`$ | index sets $`ℐ_k\cup\{0\}`$, $`x_{k,0}=0`$, $`ℙ(i_k=0)=\frac12`$ |
| (G.1) with $`\eta_k`$ | (S.1); in the application it follows from (0.2), since $`ℙ(i_k=i)=\frac12\pi_k(i)`$ and $`f_0=0`$ |
| $`\bar\eta\le1`$ | $`\bar\eta=\sum_k\eta_k^{1/2}\le1`$ by 1.4.7 |
| $`0<\mu(𝒲)<\infty`$ | finite set, $`m_w>0`$ |

The conclusions follow literally. (W1): $`C\bar\eta^2\cdot10\ell\,m(𝒲)\le\varepsilon_*\ell\,m(𝒲)`$. (W2): the case $`𝒮=\{k\}`$, for every value including $`i=0`$. (W3): at $`(t_0,y_0)`$. As $`m_w>0`$, "$`\mu`$-almost every $`w`$" means *every* $`w`$, so absolute continuity holds for all $`w`$ and all $`J`$. (W2) for $`J\setminus k`$ is (S.2) with the value $`i=0`$.

**4.2.** $`Y_w`$ is defined on $`ℝ`$ as an infimum of $`2\theta_0`$-Lipschitz functions. On $`I_P`$ $`|Y_w-y_P|\le0.73\ell+\beta_5\ell+2\theta_0\cdot5.73\ell<\ell`$. [G] needs only that the strands are Lipschitz graphs on the whole of $`I_P`$. It does not know the arcs, so crossings and graphs which differ from the arcs do no harm; the passage from graph to arc is made in [Q] by (4.4). The data depend on the grids $`\omega`$, but $`\omega`$ and $`J`$ are independent, so Proposition G is applied for each fixed value of the data, and only countably many occur.

**(n4).** Lemma G1 for the square with side $`200\rho`$. The sum runs over $`k'\ne k`$ and does not depend on $`i_k`$; Chebyshev's inequality gives $`\frac C\eta\sum_{k'}\eta_{k'}^{1/2}`$.

**(2.5).** If $`\mathrm{PF}(x_0,\rho)`$ fails, the inequality fails for every $`k_0`$, in particular for $`k_0=k`$, and that event does not depend on $`i_k`$. So the bound holds under $`ℙ^{k,i}`$ for every $`(k,i)`$.

(W2) is used in [Q] ((S.9), (n2), (n3), (S4), (S5)) only at a fixed $`t`$ and under one single condition. (W1) is used only without a condition, in Lemma S0. Both agree with what [G] proves.

**(e) Strands and box that depend on all $`f_i`$, but not on $`J`$: allowed.** In [G] the strands enter only through $`\lambda_0,𝗏_0`$. These are deterministic, and all quantities made from them ($`\alpha`$, $`𝗏`$, $`s_0`$, $`\Gamma`$, the cells) are fixed before a probability is computed. Rarity (G.1) is assumed for *all* functionals $`𝗎`$, so also for those which are built with the help of such strands. The random $`J`$ of the law and the choice $`J'`$ to which an arc belongs are different variables. See F1.

## 10. Common points

1. **Order of the choices.** $`\bar A`$ and $`C`$ are absolute for $`𝗌=1`$ and stand first in 1.4 of [Q]; $`𝜼`$ comes last. No constant depends on $`q`$, $`c_k`$, $`\pi_k`$ or $`ℙ(i_k=i)`$.
2. **Conditional probabilities.** For *every* $`(k,i)`$: Lemma G7, Proposition G8, (G.26), (W2). Only in the mean: Lemma G9, Proposition G10, (G.25), (W1). There is no hidden union over points or labels; sums over labels are controlled by $`\beta_m`$ and $`𝗍_m`$.
3. **Objects that must not depend on $`J`$:** $`\lambda_0,𝗏_0,\alpha,\Gamma,s_0,n_1,S,𝗍_m,\Phi`$, the old registers, $`\Sigma`$, $`\Delta^\circ`$, $`𝗐`$, $`\varepsilon_j`$, $`𝒲^0`$. None of them does. $`Q_J,\bar Q_J,\Delta_J,u,T`$ depend on $`J`$, and they are never used as deterministic weights.
4. **"For every $`J`$":** (W0), (W3), continuity and absolute continuity are proved for every $`J`$, without exceptional events.
5. **Measurability** is harmless: finitely many $`J`$, countably many data in 4.2.
6. **Dangerous examples.**

| Example | Where it is controlled |
|---|---|
| one label only | $`\lvert\hat p_J\rvert\le2<A`$, so $`u=0`$, $`𝖥=0`$ and $`W_J=0`$ |
| $`f_i`$ oscillates at many scales, given $`i_k=i`$ with tiny probability | $`Z^\circ\ge𝖻\alpha\lvert Dg^{k,i}\rvert^2`$: the new clock runs at every scale at which the slope of the given label varies; test in Section 12 |
| very small $`ℙ(i_k=i)`$ | $`𝔼^\circ`$ is never estimated by $`𝔼_J/ℙ(i_k=i)`$ |
| $`q`$ much larger than all constants | weights $`\beta_m`$, $`𝔼^\circ𝗇\le32\bar\eta^2`$; $`Z_J`$ is unbounded, but only $`𝔼^\circ\lvert Z_J-Z^\circ\rvert`$ is used |
| strands of all lengths through one point | in one box all strands live on the whole of $`I`$; crossings are allowed |
| the strands of label $`i`$ are those on which $`W_J`$ is bad when $`i_k=i`$ | not excluded by [G]: (W1) is *not* claimed under a condition. [Q] says so, and Theorem S is there for this reason |

## 11. Second derivations

### (A) Section 7 in the mass coordinate: Lemma G9(iii) and the energy identity

Let $`𝖼=\lambda^{-1/2}`$, $`𝖺:=𝖼^{-3}`$, $`k=s𝖼''\ge-2`$. From $`\partial_t\lambda=-(\lambda𝗏)'`$, $`\partial_s\lambda=-(\lambda𝖼')'`$ and $`\partial_s(\lambda𝗏)=\frac12(𝖼(\lambda𝗏)')'=\partial_t(\lambda𝖼')`$ the form
```math
dz=\lambda\,dy-\lambda𝗏\,dt-\lambda𝖼'\,ds
```
is closed. In the coordinates $`(z,t,s)`$ we have $`\partial_t|_z=𝖣_t`$, $`\partial_s|_z=\partial_s+𝖼'\partial_y`$, $`\partial_z=𝖼^2\partial_y`$. *These three operators commute.* A period has the length $`\Lambda`$. Moreover $`𝖣_t\log\,𝖺=-\frac32𝗏'`$ and $`s\,\partial_s|_z\log\,𝖺=-\frac32k`$. For $`\phi=\lambda w`$
```math
ℛ[\phi]=s\lambda\bigl[(𝖺w)_{zz}-w_s\bigr],\qquad𝖣_t\phi+𝗏'\phi=\lambda\,𝖣_tw,\qquad\iint W\phi^2\,dy\,dn=\iint𝖺w^2\,dz\,ds .
```
*The register.* Let $`\phi_J=\lambda w`$, $`\bar\phi_J=\lambda\bar w`$, and let a dot be $`\partial_t|_z`$. Then $`\bar w_s=(𝖺\bar w)_{zz}-\frac Ns(\bar w-w)`$ and $`\bar w=w`$ at $`s_1`$. Differentiate in $`t`$:
```math
\dot{\bar w}_s=(𝖺\dot{\bar w}+\dot{𝖺}\bar w)_{zz}-\tfrac Ns(\dot{\bar w}-\dot w),\qquad\dot{𝖺}=-\tfrac32𝗏'𝖺,\qquad\dot{\bar w}(s_1)=\dot w(s_1).
```
Let $`𝖪_s=(𝖺𝖪_z+\dot{𝖺}\bar w)_z`$, $`𝖪(s_1)=0`$. The energy estimate for $`\int𝖪^2dz`$ gives
```math
\iint𝖺\,𝖪_z^2\,dz\,ds\le\tfrac94\iint𝖺|𝗏'|^2\bar w^2\,dz\,ds=\tfrac94\iint W|𝗏'|^2\bar\phi_J^2\,dy\,dn .
```
The remainder $`r=\dot{\bar w}-𝖪_z`$ satisfies $`r_s=(𝖺r)_{zz}-\frac Ns(r-r_1)`$, $`r_1=\dot w-𝖪_z`$, $`r(s_1)=\dot w(s_1)`$. So, as $`1-\frac32k\le4`$,
```math
\frac d{ds}\int s\,𝖺r^2dz=\int𝖺r^2\bigl(1-\tfrac32k\bigr)-2s\int((𝖺r)_z)^2-2N\int𝖺r(r-r_1)\le(4-N)\int𝖺r^2+N\int𝖺r_1^2 .
```
For $`N=24`$: $`20\iint𝖺r^2\le s_1\int𝖺r^2(s_1)dz+24\iint𝖺r_1^2`$. Now take $`𝔼_J`$. By Lemma G9(i), (ii) and Lemmas 17(iii), 18, 19(i) of [V] each term on the right is at most $`C\bar\eta^2\Lambda`$. Finally $`\dot{\bar\phi}_J=\lambda(r+𝖪_z)-𝗏'\bar\phi_J`$. This is Lemma G9(iii).

*The energy identity.* In these coordinates the law reads
```math
T_z=𝖼^2(u+𝖥),\qquad-T_s=\bigl[𝖼^{-1}(u-𝖥)\bigr]_z .
```
Apply $`𝖣_t`$, with $`𝖣_t𝖼=\frac12𝗏'𝖼`$, and let $`\omega=𝖣_tT`$:
```math
\omega_z=𝖼^2(𝖾+𝗁),\quad-\omega_s=\bigl[𝖼^{-1}(𝖾-𝗁)\bigr]_z,\qquad𝖾=𝖣_tu+\tfrac34𝗏'𝖥+\tfrac14𝗏'u,\quad𝗁=𝖣_t𝖥+\tfrac14𝗏'𝖥+\tfrac34𝗏'u .
```
Hence $`\frac12\frac d{ds}\int\omega^2dz=\int𝖼(𝖾^2-𝗁^2)dz`$, and $`\omega=0`$ for $`s\ge S`$, so
```math
\tfrac12\int\lambda|𝖣_tT|^2(n_*)\,dy+\int_{n_*}^\infty\!\!\int W𝖾^2\,dy\,dn=\int_{n_*}^\infty\!\!\int W𝗁^2\,dy\,dn .
```
*No clock and no register occurs in this identity.* Insert $`𝖣_t𝖥=\Theta𝖣_tu+𝒴_J`$: $`𝗁=\Theta𝖾+𝒴_J+𝗏'[(\frac14-\frac34\Theta)𝖥+(\frac34-\frac14\Theta)u]`$, and $`|\Theta|\le\frac18`$ absorbs $`\Theta𝖾`$. This is (16.3) with $`𝒴_J`$.

### (B) Section 8: (W1) and (W2) in the limit by strong convergence

This replaces weak lower semicontinuity by Mazur's lemma. Let $`(y_i)`$ be the rational numbers. As in 18.3 subtract from $`T_J^{\varepsilon_j}`$ its value at $`(0,0)`$. Then $`|T_J^{\varepsilon_j}(t,y)|\le C_{\mathrm{data}}(1+|y|)`$ for all $`t,y`$. So the sequence is bounded in the Hilbert space $`\bigoplus_J\bigoplus_iL^2(0,1)`$ with the weights $`2^{-i}(1+|y_i|)^{-2}`$, and it converges weakly there. By Mazur's lemma some convex combinations $`S_k=\sum_{j\ge k}\theta_{k,j}T^{\varepsilon_j}`$ converge strongly. After passing to a subsequence, $`S_{k,J}(t,y_i)\to T_J(t,y_i)`$ for almost every $`t`$, for all $`J`$ and all $`i`$ at once.

*(W2).* (G.26) is stable under convex combinations: $`𝔼^\circ|S_{k,J}(t,y)-S_{k,J}(t,y')|\le C\bar\eta^2(|y-y'|+2\sup_{j\ge k}\varepsilon_j)`$ for every $`t`$ and every condition. Let $`k\to\infty`$. For almost every $`t`$, with *one* null set for all conditions, and for all rational $`y,y'`$, $`𝔼^\circ|T_J(t,y)-T_J(t,y')|\le C\bar\eta^2|y-y'|`$. Continuity of $`W_J`$ gives every $`t`$ and all $`y,y'`$, and integration of $`|\partial_yW_J|`$ gives the oscillation.

*(W1).* Let $`g_k(J,t,w)=\sum_j\theta_{k,j}\int\varrho_{\varepsilon_j}(z)T_J^{\varepsilon_j}(t,Y_w^{\varepsilon_j}(t)+z)\,dz`$. By convexity of the square and (G.25), $`𝔼_J\int_{|Y_w(0)|\le r_1}\int_0^1|\partial_tg_k|^2dt\,d\mu^+\le C\bar\eta^2\mu(𝒲)`$ for large $`k`$. Since $`T_J^\varepsilon`$ is $`(\bar A+1+q)`$-Lipschitz in $`y`$, $`|g_k-S_{k,J}(t,Y_w(t))|\le2(\bar A+1+q)\sup_{j\ge k}\varepsilon_j\to0`$. The $`S_{k,J}(t,\cdot)`$ are equi-Lipschitz, so $`g_k\to T_J(t,Y_w(t))`$ for almost every $`t`$ and every $`w`$. By Fatou's lemma and weak compactness in $`H^1(0,1)`$, for almost every $`w`$ and all $`J`$ the function $`T_J(\cdot,Y_w(\cdot))`$ agrees almost everywhere with an absolutely continuous function, with the estimate (W1). Let $`r_1\to\infty`$. The construction of $`U_J`$ in 18.5 is then the same as in the text.

## 12. Attempts to break the statements

By hand: the examples in Section 10; in Lemma G2 the worst events, those on which the sum over the labels is large; many simultaneously excited labels in Lemma G7; $`𝗍_0\to0`$ in Lemma G4; the given labels inactive ($`g^{m,l_m}=0`$) or barely excited ($`|z_m|\approx𝗍_m`$) in Lemma G5(iii). Nothing failed.

By computer. *This is illustration, not proof; nothing above depends on it.*

1. *Computer algebra:* 26 identities, no failure: (8.2) and (G.21) for five monomials in several slopes, the formula for $`𝖣_t𝖥`$, (14.3) for $`\bar\phi_J`$, and the identities for the register in derivation (A).
2. *Lemmas G4, G5* for $`𝗌=1,2,3`$, 1500 random points each: every inequality with an explicit constant holds, $`\Phi`$ is convex at all points, and the constants in G4(c) and G5(iv) are about 5 and 17.
3. *The law (G.13)* with a register depending on $`J`$ and moving, crossing strands. ($`A`$ was made artificially small here and in item 5, because with the true $`A`$ two labels give $`u=0`$.) The residual of $`𝖣_t𝖥=\Theta𝖣_tu+𝒴_J`$ goes to 0 with the grid (1.5e-4, 1.8e-5, 2.5e-6 for 128, 192, 256 points). Without the new term it stays at about 9.5e-4. So the term is needed and is the right one. At $`n_*=n_0`$ the defect in the energy identity is at most 3e-6 of $`\int\lambda|𝖣_tT|^2`$ in all six runs.
4. *Lemma G7(i)*, $`𝗌=1`$: the largest quotient $`𝔼^\circ|Z_J-Z^\circ|/(\bar\eta^2Z^\circ)`$ that I found is 11.9, 5.2, 5.0, 4.2, 4.1 for $`q=2,5,20,100,400`$ (Monte Carlo errors up to 1.1). It does not grow with $`q`$.
5. *A label of vanishing probability, active at all scales, under its own condition* (uniform density, $`𝗌=1`$, $`A=1`$). The rare values of a second label have slopes that live on disjoint windows of scales. The table shows how $`𝔼[|u|\mid i_1=l]/\bar\eta^2`$ changes with the number of scales. With the clock of [V] it grows linearly; with the clock of [G] it saturates. Halving the mesh and dividing the time step by 4 changes no printed digit in the first and third rows. (Computed by differences, $`Z_J`$ has some small negative values, down to −0.012, where $`\Phi''`$ varies on a scale below the mesh. The exact formula is not negative there, as Lemma G6 says.)

| Scales | Clock made from $`Q`$ | Clock made from $`Q_J`$ |
|---|---|---|
| 101 → 553 | 0.126 → 0.628 | 0.113 → 0.263 |
| 201 → 804 | 0.270 → 1.040 | 0.202 → 0.313 |
| 402 → 1206 | 0.539 → 1.597 | 0.296 → 0.342 |

## 13. Limits of this audit

* The statements of [V] and [BOX] are taken as given; I checked that they are used correctly, not their proofs.
* I read [Q] once completely, and Sections 0 to 4.2 and 8 closely, for the interface. The proof of Theorem S and Sections 5 to 7 of [Q] are not judged here.
* The numerical tests are small and are no evidence for the constants.

**Programs** (in `checks/dunford-pettis-plane-2`, with their outputs): `cas_law_g.py`, `phi_test.py`, `phi_lib.py`, `law_J.py`, `comp_test.py`, `multiscale.py`, `multiscale_fine.py`, `check_Z.py`, `run_*.sh`, `out_*.txt`.
