# Audit of Sections 2 and 3 of "Drift of the actions of the KdV, NLS and Benjamin–Ono equations on the circle under analytic Hamiltonian perturbations which are not local"

*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the paper; the same agent had written the first report on each of the Parts 6 and 9 of the note, and the proof of Lemma 2.2 of the paper is due to it. No human has checked the paper or this report. The object is the paper `papers/p136-drift-of-actions-non-local-perturbations.tex` in the version before the corrections (43 pages, sha256 of the .tex `2d8c15d7646ca8b4...`); line numbers refer to that version. The part of this auditor: Sections 2 and 3. Findings F1 to F6 and the two suggestions in Section 6 are carried out in the published version, partly in other words. The programs are in `checks/paper-4-audit-1/`. sha256 of the original report: `44a8369f498e93b7cb577c76328c9730d7124c93d7524496dbebddea0747d69e`.*

Auditor 1 (an AI agent, Grok Build), 31 December 2026.

Audited file: `p136-drift-of-actions-non-local-perturbations.tex`, sha256 `2d8c15d7646ca8b497b9069ac135daccae63a9fc01381f5d9277a2d7ae99fed1`, and its PDF (43 pages), sha256 `4eb61790a2a131de5b09da7257b10e6b3e6639278b5fd3d1234cfaf796a67488`. Line numbers are those of the .tex, equation numbers those of the PDF.

**What I did.** I read Sections 2 and 3 (l. 278 to 838) four times line by line and re-derived every inequality, exponent and sign. I checked the three places where Proposition 3.3 is applied (Sections 4.9, 5.3, 6.4) hypothesis by hypothesis. The rest of the paper I read as a reader. I opened the public notes and their audits only after my opinion on Sections 2 and 3 was written down. I am also the first auditor of Parts 6 and 9 of the notes, so I knew an older form of Section 2.

---

## 1. Verdict

**Paper as a whole: VALID WITH MINOR FIXES.** For Sections 2 and 3 this is the result of a complete check; for the other sections it is the opinion of a reader. I found no gap, no wrong constant and no wrong exponent. No finding changes a theorem.

| Statement | Verdict | The constants depend on |
|---|---|---|
| Proposition 2.1 | **VALID** | nothing: $`0.70`$, $`1.02`$, $`13`$, $`3`$, $`4\pi`$, $`c_*`$ are absolute. $`m`$ enters only through $`K=m+2`$, the weights only through $`𝖢`$ |
| Lemma 2.2 | **VALID** | contains no constant; uses only smoothness and (A2) |
| Lemma 2.3 | **VALID** | absolute ($`\frac1{50}`$, $`2`$); uses (A2), (A3) and $`G\le0.006`$ |
| Lemma 2.4 | **VALID** | $`c_1,c_2`$ absolute; explicit in $`𝖢`$, $`K_{𝖼}`$, $`r_1`$ |
| Lemma 2.5 | **VALID** | $`25`$ absolute; explicit in $`K,\Lambda`$ (rightly not $`K_{𝖼}`$) |
| Lemma 2.6 | **VALID** | absolute; $`\delta_*`$ explicit in $`K,\Lambda,𝗐`$ |
| Lemma 3.1 | **VALID** | $`C(R)`$ depends only on $`R`$ and on the case (a) or (b); not on the cells and not on the weights $`w`$ |
| Lemma 3.2 | **VALID** | explicit in $`r,h,\varrho,M_g`$ |
| (N1), (N2), (N3) | **VALID** | absolute |
| Proposition 3.3 | **VALID WITH MINOR FIXES** (F1) | "small $`\varepsilon`$" depends only on $`A`$, $`q`$ and the functions $`\rho,\kappa,\beta`$; not on $`\Phi`$, the chain, $`\rho_j`$, $`\omega_n`$ |
| Remark 3.4 | **VALID** | as Proposition 3.3 |
| Lemma 3.5 | **VALID** | contains no constant |

The other numbered statements (Theorems 1, 3, 4, 5, Corollaries 2, 6, Lemmas 4.1 to 4.7, Proposition 4.5, Lemma 5.1, Lemmas 6.1, 6.2, Proposition 6.3 and the remarks) belong to the other auditors. As a reader I have no objection to any of them.

---

## 2. Findings

**F1. "$`n\in E`$" is missing (minor; a formal error without consequences).** Lines 749 (3.18), 772 (3.22), 794 (3.25), 1190, 1206.
- *What is wrong.* The formulas are stated for $`n\in S(D_j)\cup S(Y_j)`$, and $`j`$ runs up to $`m+1`$. But $`S(D_{m+1})`$ is not contained in $`E`$. There (3.18) gives two different values, $`J_n^0=\omega_n\rho_{m+1}`$ and $`J^0_n=0`$, and $`\omega_n`$ is not defined. Read literally, (3.22) is false for these $`n`$, because $`J_n=0`$.
- *Consequence.* None. The lower bound is used only for $`n\in E`$. Proposition 6.3(a) has the correct form.
- *Correction.* Write $`n\in E\cap(S(D_j)\cup S(Y_j))`$ in the five places.

**F2. The gain at a corner (minor; misleading sentence in the introduction).** Line 258, Section 1.6: "the gain in length, about $`4^{-m}`$, is smaller than the cost of leaving the network."
- *What is wrong.* $`4^{-m}`$ is the gain for a detour at distance $`1`$ from the corner. The curve may leave the lines much farther away, and the proof bounds the gain at a corner only by about $`2^{-m}`$ (the number $`0.21K2^{-m}`$ in Section 2.6). In the example with $`m=5`$ in Section 7 below the gain per corner is $`0.034`$, against $`2^{-m}=0.031`$ and $`4^{-m}=0.001`$. With $`4^{-m}`$ the reader cannot see why $`2^{-m}\ll\sqrt\varepsilon`$ is needed.
- *Correction.* "but the gain in length, at most about $`2^{-m}`$, is smaller than the cost of leaving the network, which is $`\sqrt\varepsilon`$ up to a factor $`\varepsilon^{o(1)}`$."

**F3. Wrong attribution (minor).** Line 1678, Provenance: "the treatment of the weights in Lemma 2.4(b) follows a second derivation of the first auditor of Part 9."
- *What is wrong.* The proof in the paper uses the whole length $`L_1`$, with $`\delta=(6𝖢\eta)^{1/2}`$ and the result $`c_1K^{-4}𝖢^{-2}`$. This is the argument of the author of the notes: `NOTE-PART-9.md`, Section 48, item 3 of the proof. The second derivation in `AUDIT-PART-9-A.md`, Section 4, uses a window of free length and gives $`𝖢^{-1/2}`$; the paper does not use it. (The other half of the sentence is right: the proof of Lemma 2.2 is that of `AUDIT-PART-6-A.md`, Section 5.)
- *Correction.* "The weights are treated as in Section 48 of Part 9. (The first auditor of Part 9 gave a second derivation of Lemma 2.4(b), with the factor $`𝖢^{-1/2}`$ in the place of $`𝖢^{-2}`$; it is not needed here.)"

**F4. $`\tau_i`$ is not defined in the proof (cosmetic).** Line 573: say that $`\tau_i`$ is the value of $`\sigma`$ at $`X_i`$, with $`\tau_0=0`$ and $`\tau_{N+1}=\sigma_1`$.

**F5. Direction of the time (cosmetic).** Line 254: "after a scaling of the time (with a change of its direction)". This is true for NLS ($`\sigma=-64\kappa t`$) and Benjamin–Ono. With the signs of (4.1) it is not true for KdV ($`\sigma=+1536\kappa t`$, l. 1194).

**F6. Constants $`C`$ in the proof of Proposition 3.3 (cosmetic).** Line 790: they depend also on the function $`\Upsilon_0`$, which is chosen once and for all.

---

## 3. Answers to single questions

### (a) Section 2

*Norms.* The identification $`P=(𝖼_k^{-1}X_k)_k`$ turns $`|\cdot|_{𝖼}`$ and $`|\cdot|_{𝖼*}`$ into one Euclidean norm and $`P\cdot X`$ into the scalar product. Then $`\partial_P𝖧`$ is the gradient, and $`(𝖼_kP_k)_k`$ corresponds to $`P`$. So (A2) and (A3) take the form stated in the conventions, and the weights can enter only where a concrete vector or form is measured. I went through all such places:

| Place | What is used about the weights |
|---|---|
| (D2): $`1\le\lvert v_i\rvert\le1.385`$ | $`𝖼_0=1`$ for the lower bound, $`𝖼_k\ge1`$ for the upper bound |
| (D3), (2.10); $`\lvert\xi\rvert\le\frac15K^{1/2}`$; Lemma 2.5 | $`𝖼_k\ge1`$ and (D2) only, so $`K`$ and not $`K_{𝖼}`$ is right |
| (2.8), Lemma 2.4, $`\lvert P'\rvert\le9K_{𝖼}\Lambda𝗎`$ | $`𝖼_k\le𝖢`$; the norms are $`(𝖼_j+4𝖼_{j+1})^{1/2}`$, $`(𝖼_{j+1}+𝖼_j)^{1/2}`$, $`(𝖼_{j+1}+2𝖼_j)^{1/2}`$ |
| last step of Lemma 2.6; lower bound of $`\sigma_1`$ | $`𝖼_0=1`$: a bound in the norm is a bound for the component $`d_0`$ |

$`K_{𝖼}=𝖢^{1/2}K`$ is used correctly everywhere: in (A4), in $`r_1`$, in Lemma 2.4(b),(c) and in the bound of $`P'`$. The number $`K`$ alone in $`E_+`$, $`\delta_*`$, "$`2K|e|_\infty`$" and $`0.21K2^{-m}`$ is right, too.

*Use of the hypotheses.*
- (A1): the lower bounds give the left side of (2.11), i.e. the barrier; the upper bounds give the right side of (2.11), Lemma 2.5 and the bound of $`P'`$.
- (A2): everywhere, also for $`𝗁`$, because $`V(P,0)=0`$. (A3): only in (2.12).
- (A4), first inequality: Lemma 2.4. Second: (2.11), Lemma 2.5, $`|P'|\le1`$. Third: $`\delta_*\le0.029`$ and $`L_1\ge10^8`$. Fourth: Step 1 of Section 2.6, and $`2^m\ge\max(L_1,K)`$.

The order of the choices is $`c_1`$, $`c_2`$, $`c_*`$, (A4). No constant is used before it is chosen. The example of consistent parameters in l. 310 is right.

*Existence of minimisers and Lemma 2.2.* The proof is complete. In (i) the lower semicontinuity uses only that $`Q(t)\in𝒟_{\gamma(t)}`$ is bounded and measurable and that $`ℒ`$ is uniformly continuous on compact sets. In (ii) $`𝒯=\frac12ℒ^2`$ is $`C^1`$ at $`v=0`$, because $`\lambda^{-1}`$ is homogeneous of degree $`1`$ in $`v`$. The inverse of $`v\mapsto\partial_v𝒯`$ is smooth by the implicit function theorem for $`𝖧(Q/\tau,X)=\frac12`$. The signs in (2.6) are right. $`ℒ`$ is not symmetric in $`v`$. This is nowhere assumed, and the sign $`\iota`$ in Lemma 2.4 takes care of the arcs which end at the point.

*Lines.* (D1) to (D3) are right. $`\theta_{m+1}(x_i)=0`$ holds because $`\theta_m(x_i)\in\{0,2^{-m}\}`$; so $`e_m(v_i)=0`$. If both forms $`A_j,B_j`$ vanish at $`v_i`$, then $`b'=0`$, and (2.16) covers this case.

*The chain.* Step 1: a bad index has two arcs, one on $`\gamma_{i-1}`$ and one on $`\gamma_i`$, and the two arcs on one curve are disjoint because $`|\gamma_i|\ge2L_1`$. In units of $`c_1c_2^2K_{𝖼}^{-14}\Lambda^{-2}\sqrt{𝗐}`$ the gain per bad index is at least $`1.6\cdot10^{-9}`$ and the loss at most $`0.21\cdot10^{-9}`$. To compare one corner alone would not be enough, because $`E_+`$ at a neighbour in $`𝒢\setminus𝒢'`$ can be larger than the barrier; the block argument is needed, and it is right. Step 2 is right; it needs Step 1, because $`X^*-g_i`$ has to be in $`𝒢`$.

*The new lower bound.* $`d_0`$ grows by $`2\pi2^m(N+1)\ge\pi4^m`$, and $`|\frac d{d\sigma}d_0|\le|P_{d_0}|+0.01\le1.02`$. So $`\sigma_1\ge3.07\cdot4^m`$. Right.

### (b) Number of degrees of freedom

**Yes, and all constants are uniform.** For given $`𝗎,𝗐,\Lambda`$ the number $`m`$ is bounded from below by the last inequality of (A4), and from above only by

```math
K_{𝖼}\le\min\Big(\tfrac1{20}(𝗎/𝗐)^{1/4},\ \frac{10^{-3}}{\Lambda𝗎},\ \frac{10^{-8}}{\Lambda\sqrt{𝗐}}\Big).
```

So $`m`$ may be any power of $`\log\frac1\varepsilon`$ if $`𝗎/𝗐`$ is a sufficiently large power of $`\log\frac1\varepsilon`$, and even a small power of $`\frac1\varepsilon`$ if $`𝗎/𝗐`$ is a power of $`\frac1\varepsilon`$. In Proposition 3.3 $`(𝗎/𝗐)^{1/4}=\rho^{-(A+1)\beta/2}\ge\ell^8`$ and $`m=\big(\frac1{2\log2}+o(1)\big)\log\frac1\varepsilon`$, so only a linear growth is used. The dimension enters the proofs only through sums with at most $`K`$ terms ($`G_i`$, $`P'`$, $`|\xi|`$, $`|v_i-v_{i-1}|`$) and through the $`m+1\le K`$ steps of the descent in Lemma 2.4(b).

### (c) Lemma 3.1

- *(C1), (C2)* hold for both systems. (3.4), (3.5) and (3.8) are right. In (3.8) no other term survives: a term whose modes are all in $`E`$ belongs to a cell $`c_j`$ of the chain, with $`j<m`$, $`j=m`$, or $`j\le m`$ for the three kinds.
- *Convergence.* There are 12 monomials for each cell, and each mode occurs two or four times. The largest number of factors is $`16+32+32=80`$ in case (a). In case (b) fewer than $`R^2`$ modes have $`|v|_{(n)}>1`$, so $`M_R=(1+R)^{4R^2}`$ works for cells of any length. The two factors which are singled out give at most $`\sum_n|v|_{(n)}^2`$, because $`c\mapsto c^+`$ is injective.
- *Pointwise bound (3.6).* Right: every monomial which contains the mode $`n`$ contains at least two factors $`\zeta_n,\bar\zeta_n`$, and $`n`$ occurs in at most two terms of (3.2). $`C(R)`$ does not depend on $`n`$, on the cells or on $`w`$. Hence the gradient maps every $`𝔥_w`$ to itself. The proof of analyticity (weakly holomorphic on complex lines and locally bounded) is complete.
- *Consequences.* The subspaces $`\{v_{\pm n}=0,\ n\notin M\}`$ are invariant, and $`|\dot I_n|\le C\varepsilon I_n`$ with $`C`$ depending only on $`|v|_{𝔥}`$, which is constant along the solutions in all three cases.

### (d) Lemma 3.2 and the two systems of cells

The identity $`\sum_{a<B}\tau_aT_{ah}=\prod_{i\le r}(1-T_{2^ih})`$, the volume $`2^{r(r+1)/2}h^{r+1}`$, the range $`[0,(B-1)h]`$ and Cauchy's estimate are right. So are the numbers in (3.9) and the modes of the cells (3.10). The map $`c\mapsto c^+`$ gives one chain for every $`\nu\ge0`$, which starts at $`2^\nu-1`$. In (N3) the exponent is $`\frac18\cdot5`$, and $`2^{5/8}<2`$. The lengths $`\beta_j`$, the block boundaries and (3.13) are right. The iterated tent map: see (a).

### (e) Proposition 3.3

*Where each hypothesis is used.*

| Hypothesis | Use |
|---|---|
| $`\rho\le\ell^{-1}`$ | $`15\le\rho^{-1}`$; $`r_e\le\ell^{-8}`$ |
| $`\rho^A\le\kappa\le\rho^{-A}`$ | only (A1) |
| $`8\le\beta\le\ell`$ | $`\beta\ge8`$ only for $`r_e`$ |
| $`\ell^{-1}\beta\log\frac1\rho\to0`$ | $`\Lambda`$, $`\rho^{-1}`$ and their powers are $`\varepsilon^{-o(1)}`$ |
| $`\beta_j\le\beta`$; $`𝖼_j\le K^{1/2}`$ | number of factors in $`U_j,W_j`$; $`𝖢=K^{1/2}`$ |
| $`\rho\le\rho_j\le1`$; $`\rho_j\ge2^{-j}`$ | (3.26), (A1) and (iii); (i) |
| (3.20), second inequality; the other three | (iii); (A2) |

*Order of the choices.* $`A,q,\rho,\kappa,\beta`$; then $`𝗎,𝗐,\Lambda`$; then $`m`$; then $`K`$, $`𝖢=K^{1/2}`$, $`K_{𝖼}=K^{5/4}`$; then $`\rho_j,\omega_n,\Phi`$, which are arbitrary within (3.17), (3.20). There is no circle. Section 5.3 below derives all exponents a second time.

*From the variational solution to the equation.*
1. Proposition 2.1 gives a solution for the truncated Hamiltonian.
2. (iii) and $`0\le(v_i)_k\le2^{-j}\le\rho_j`$ give $`|P_k|\le1.04\rho_k<1.1\rho_k`$. So the truncation is not active, and we have a solution of (3.21).
3. Lemma 3.5 lifts it to $`(J,\vartheta)`$. It needs $`X(0)=0`$, which Proposition 2.1 gives.
4. The linear flow and the scaling of the time are undone. For NLS and Benjamin–Ono the time is reversed; this is allowed because $`𝖯_E`$ is even in $`X`$.
5. $`\{v_{\pm n}=0,\ n\notin E\}`$ is invariant, so this is a solution of the full system in the Birkhoff coordinates.

I checked the signs in all three cases by hand and with a program (Section 7, item 7).

*Remark 3.4* is right. It uses that the proof bounds the error in (3.23) also in the norm.

### (f) Test of the variational proposition

See Section 7, items 2 to 4.

---

## 4. Proposition 3.3 where it is applied: all hypotheses are satisfied

| | KdV (4.9) | NLS (5.3) | Benjamin–Ono (6.4) |
|---|---|---|---|
| $`A`$, $`q`$ | $`1`$, $`1536`$ | $`3`$, $`64`$ | $`1`$, $`48`$ |
| $`\rho`$ | $`2^{-\lambda^2/8}`$, $`\lambda=\log_2(\ell+1)`$ | $`\ell^{-(2p+3)}`$ | $`\ell^{-(2s+3)}`$ or $`e^{-\ell^{1/2}}`$ |
| $`\beta`$ | $`64(\ell+1)^{1/2}`$ | $`8`$ | $`8`$ |
| $`\rho^A\le\kappa\le\rho^{-A}`$ | $`\kappa`$ fixed, $`\varepsilon\le\varepsilon_0(\kappa)`$ | $`\kappa=\ell^{-(4p+11)}`$, and $`6p+9\ge4p+11`$ | $`\kappa`$ fixed, $`\varepsilon\le\varepsilon_0(\kappa)`$ |
| $`\ell^{-1}\beta\log\frac1\rho\to0`$ | order $`\ell^{-1/2}(\log\ell)^2`$ | order $`\ell^{-1}\log\ell`$ | at most $`8\ell^{-1/2}`$ |
| (3.17) | (N1), (N2), $`j+1\le K\le\ell`$ | $`\rho_j=\max(2^{-j},\rho)`$, $`𝖼_j=1`$ | the same |
| $`\omega_n`$ | $`6`$ | $`6`$ | $`6`$ or $`12`$ |
| (3.20) | Prop. 4.5; bounds $`C𝖼_k\kappa^{1/2}\rho_k`$ and $`C\kappa^{1/2}`$ | $`C\kappa K^{5/2}\le\frac\rho{200}`$, $`C\kappa\rho^{-1}K^5\to0`$ | $`\Phi=0`$ |
| exponent of $`\rho^{-1}`$ in (iv) | $`90\beta`$ | $`1440`$ | $`720`$ |

- *KdV.* (3.20) is needed for all $`P`$. Because of the truncation $`I=\kappa\tilde J(P)`$ satisfies (4.17) for all $`P`$, also at the mode $`b_m`$, since $`\rho\le\rho_m`$. $`\kappa_*`$ is chosen before $`\varepsilon`$ and depends only on absolute constants. The factor $`\rho_k^{-1}`$ from $`\Upsilon_0''`$ is compensated exactly by the factor $`\rho_k`$ from Proposition 4.5.
- *NLS.* The proof gives $`|\partial_P\Phi|\le\frac\rho{200}`$ in the Euclidean norm, which is what Remark 3.4 needs.
- *Benjamin–Ono.* (3.19) is not used for the unequal $`\omega_n`$; Lemma 6.2(b),(c) takes its place. With $`\omega_n=12`$ at $`t+4`$, $`t+7`$ the bracket is $`12+12-4\cdot6=0`$. The modes $`t+5,t+6`$ are not in $`E`$, and in the block of $`D_{c_m}`$ the additional mode is $`b_{c_m}=t+3`$, which does not occur in Lemma 6.2(c).

---

## 5. Second derivations of the critical steps

### 5.1 The barrier, Lemma 2.4(b), with a better power of $`𝖢`$

Let $`r=|y(\xi)|_\infty\ge2K|e|_\infty`$ and $`|y_{j_0}|=r`$. Since $`|y_{m+1}|=|e_m|\le|e|_\infty`$,

```math
\sum_{j=j_0}^m\big(|y_j|-|y_{j+1}|\big)\ge r\Big(1-\frac1{2K}\Big)
```

with at most $`K-1`$ terms. So $`|y_j|-|y_{j+1}|\ge\frac rK`$ for some $`j`$. Then $`|A_j(\xi)|\ge\frac rK`$ and $`|B_j(\xi)|\ge\frac rK-|d_j|\ge\frac r{2K}`$. Hence $`\mu:=\min(|A_j(\xi)|,|B_j(\xi)|)\in[\frac r{2K},\frac14]`$.

Let $`0<T\le L_1`$. On $`[0,T]`$ both forms differ from their values on the straight line by at most $`\delta_T=(6𝖢Tℐ)^{1/2}`$. If $`\mu^2\ge1000\delta_T^2`$, the computation in the text, with (2.16) on $`[0,T]`$, gives $`ℐ\ge0.0006\,𝗐T\mu^4`$. Otherwise $`ℐ>\mu^2/(6000\,𝖢T)`$. Take $`T=\min\big(L_1,(3.6\,𝖢)^{-1/2}L_1/\mu\big)`$. As $`\mu\le\frac14`$, in both cases

```math
ℐ\ge0.0006\,𝖢^{-1/2}\sqrt{𝗐}\,\mu^4\ge3.7\cdot10^{-5}\,𝖢^{-1/2}K^{-4}\sqrt{𝗐}\,r^4 .
```

This is stronger than $`160^{-4}𝖢^{-2}K^{-4}\sqrt{𝗐}\,r^4`$. (The window is that of `AUDIT-PART-9-A.md`, Section 4; the pigeonhole argument replaces the descent.)

### 5.2 Step 1 of Section 2.6 and the powers in (A4)

For $`\xi\in𝒢`$ let $`a(\xi)=|e|_\infty^2/r_e^2+|y|_\infty^2`$. Since $`\sqrt{𝗎}\,r_e^2=\sqrt{𝗐}`$, the cost in Lemma 2.5 is $`E_+(\xi)=25K\Lambda\sqrt{𝗐}\,a(\xi)`$.

*One barrier for all $`\xi\in𝒢`$:* $`ℐ_i(\gamma)\ge\frac{c_1}4K_{𝖼}^{-4}\sqrt{𝗐}\,a(\xi)^2`$ for the arcs of Lemma 2.4. Let $`x=|e|_\infty^2/r_e^2\le1`$.
- If $`|y|_\infty^2\le x`$, then (a) gives $`ℐ\ge\frac{\sqrt{𝗐}}{40𝖢}x\ge\frac{\sqrt{𝗐}}{160𝖢}a^2`$.
- Otherwise $`|y|_\infty>|e|_\infty/r_e\ge2K|e|_\infty`$, and (b) gives $`ℐ\ge c_1K_{𝖼}^{-4}\sqrt{𝗐}\,|y|_\infty^4`$ with $`|y|_\infty^2\ge\frac a2`$.

Let $`(\xi_i)`$ be a minimum of $`\Sigma`$, $`a_i=a(\xi_i)`$, $`c=\frac{c_1}{100}K_{𝖼}^{-4}`$, $`G=25K\Lambda`$ and $`\lambda=0.21K2^{-m}𝗐^{-1/2}`$. For $`1\le p\le q\le N`$ we compare with $`\xi_p,\dots,\xi_q`$ replaced by $`0`$. With (2.13), Lemma 2.5 and (2.10) this gives

```math
c\sum_{i=p}^qa_i^2\ \le\ G\,(a_{p-1}+a_{q+1})+(q-p+1)\lambda .\qquad(*)
```

Suppose $`\xi_{i_0}\in\partial𝒢`$. Then $`a_{i_0}\ge10^{-2}`$. Let $`s=10^{-4}c/(4G)`$, let $`[p,q]\ni i_0`$ be the maximal interval with $`a_i>s`$, and $`n=q-p+1`$. By $`(*)`$

```math
c\big(10^{-4}+(n-1)s^2\big)\le2Gs+n\lambda=\tfrac12\,10^{-4}c+n\lambda ,
```

so $`n\lambda\ge c\big(\frac12\,10^{-4}+(n-1)s^2\big)\ge ncs^2`$, i.e. $`\lambda\ge cs^2`$. Hence no $`\xi_i`$ lies on $`\partial𝒢`$ if $`\lambda<cs^2=10^{-18}c_1^3K_{𝖼}^{-12}K^{-2}\Lambda^{-2}`$, that is, if

```math
2^{-m}<4.7\cdot10^{-18}\,c_1^3\,K_{𝖼}^{-12}K^{-3}\Lambda^{-2}\sqrt{𝗐} .
```

In (A4) we have $`c_*=10^{-9}c_1c_2^2=10^{-17}c_1^3`$ and the power $`K_{𝖼}^{-15}`$. So this derivation, which does not use $`𝒢'`$, gives the same powers of $`K`$ (for $`𝖢=1`$), $`\Lambda`$ and $`𝗐`$, and the same constant up to a factor $`2.1`$. It also shows where the powers come from: the barrier is quadratic and the cost of the test curve is linear in $`a`$.

### 5.3 The parameters of Proposition 3.3

Let $`x=(A+1)\beta\log\frac1\rho`$; by (3.14) $`x=o(\ell)`$. Then $`\log\frac{q𝗎}\varepsilon=-3x`$, $`\log\frac{q𝗐}\varepsilon=-5x`$, $`\log\Lambda=10x`$. A product of at most $`3\beta`$ factors in $`[\rho,\rho^{-1}]`$ and a power $`\kappa^a`$, $`0\le a\le3\beta`$, lies in $`[e^{-3x},e^{3x}]`$; with $`5\beta`$ it lies in $`[e^{-5x},e^{5x}]`$. So $`U_j/𝗎\in[1,e^{6x}]`$ and $`W_j/𝗐\in[1,e^{10x}]=[1,\Lambda]`$, which is (A1). Moreover

```math
m\log2=\log\frac{\ell^{20}\Lambda^2}{c_*\sqrt{𝗐}}+O(1)=\tfrac\ell2+\tfrac12\log q+22.5\,x+20\log\ell+O(1).
```

So $`4^m=q\,\ell^{40}\varepsilon^{-1}e^{45x}`$ up to a constant factor. This is (3.16), with $`e^{45x}=\rho^{-45(A+1)\beta}`$: $`\rho^{-90\beta}`$, $`\rho^{-1440}`$, $`\rho^{-720}`$ for KdV, NLS, Benjamin–Ono.

The first inequality of (A4) follows from $`r_e=e^{-x/2}\le\rho^8\le\ell^{-8}`$ and $`K\le\ell`$, the last one from $`K_{𝖼}^{15}=K^{75/4}\le\ell^{20}`$. The upper bound in (iv) needs $`16\pi q/c_*^2\le\ell`$, that is $`\ell\gtrsim10^{90}`$; this is harmless, and the paper says in Section 7, (6), that $`\varepsilon_0`$ is extremely small. All other smallness conditions have the form (fixed powers of $`\Lambda,\rho^{-1},\beta,K`$) times a positive power of $`\varepsilon`$: $`\Lambda𝗎=\varepsilon^{1-o(1)}`$, $`\Lambda\sqrt{𝗐}=\varepsilon^{1/2-o(1)}`$, $`\delta_*=\varepsilon^{1/6-o(1)}`$.

---

## 6. Readability

An expert who sees the text for the first time can read Sections 2 and 3. Section 2 is self-contained; the proofs are short and complete, and nothing is superfluous. Two optional suggestions:

1. *Section 3.3.* $`\Upsilon_0`$, $`\tilde P`$ and $`\tilde J`$ are defined inside the proof of Proposition 3.3, but Sections 4.9, 4.11 and 5.3 use them to define $`\Phi`$. It would be clearer to define them before the proposition.
2. *Section 2.6, before "Old sum".* One sentence would help: "It is not enough to replace $`\xi_{i_0}`$ alone: if a neighbour is not in $`𝒢'`$, the cost $`E_+`$ of a test curve which starts there may be larger than the barrier at $`\xi_{i_0}`$."

No sentence in Sections 2 and 3 claims more than is proved. The PDF of these sections (pages 7 to 19) has no undefined references and no typesetting errors.

---

## 7. Programs (numerical evidence is not proof)

The programs and their outputs are in `checks/paper-4-audit-1/`. Items 3 and 4 use programs from my audit of Part 9; their printed labels are those of the notes (Lemma 34.4 is Lemma 2.4, (48.1) is (2.7)).

1. `check_sec2.py`: all numerical inequalities of Section 2 in exact or interval arithmetic. Lemma 2.3 for 4000 random systems with 2 to 6 degrees of freedom: the minimum of $`[ℒ-P_i\cdot v]/[(1-\cos\phi)+G]`$ is $`0.993`$ (needed: $`0.02`$), the maximum of $`[ℒ-P_i\cdot v]/[\sin^2\phi+G]`$ is $`1.004`$ (allowed: $`2`$).
2. `two_lines.py`, point (f), two degrees of freedom: $`𝖧=\frac12|P|^2-𝗐(1-\cos y)(1-\cos(ny-d))`$, two lines with the angle about $`\frac1n`$ which meet at a lattice point, $`5\le n\le320`$. The minimal curve follows both lines and passes the corner at the distance $`\approx0.3/(n\sqrt{𝗐})`$; $`\max|P-P_i|`$ is between $`0.55/n`$ and $`0.75/n`$; the gain in length is $`0.15`$ to $`0.18`$ times $`n^{-2}𝗐^{-1/2}`$.
3. `barrier_test.py`: Lemma 2.4(a),(b) for one $`j`$. The functional, to leading order in the angle $`\phi`$, is minimised over paths for 1560 choices of the weights (up to $`256`$) and of $`a,b,b'`$. The minimum always satisfies the bounds of the text and of Section 5.1.
4. `chain_min.py`, output `chain_paper4.txt`: the network of Proposition 2.1 with constant $`U_j`$, $`W_j`$ and weights up to $`K^{1/2}`$. For $`m=5`$ (13 degrees of freedom, 17 lines, $`𝗐=0.02`$) the minimal curve follows all 17 lines, one after the other; $`|P-P_i|\le0.034`$ on every segment; $`\sigma_1=3.99\cdot4^m`$, between $`3\cdot4^m`$ and $`4\pi4^m`$; $`P_{y_0}`$ moves from $`0.000`$ to $`0.381`$. The broken line is longer than the minimal curve by $`0.541`$, i.e. $`0.034`$ for each of the 16 corners. (A4) is far from satisfied there: the curve passes the lattice points with $`|y(\xi)|_\infty`$ between $`0.57`$ and $`0.69`$, outside the set $`𝒢`$ of the proof. So this is only an illustration.
5. `check_sec3.py`: (C1), (C2) and the chains for $`c<3000`$ and (3.13), in integers; (N1) to (N3) for $`j<20000`$; Lemma 3.2(b) for $`g=1/(x-p)`$; (3.2) = (3.5), (3.8), the invariance (iii), and the formulas for $`U_j,W_j,𝗁,V`$.
6. `check_param33.py`: all smallness conditions of Proposition 3.3 in logarithmic form for the parameters of the three applications. All hold for large $`\ell`$.
7. `full_vs_reduced.py`: the full equations in the variables $`\zeta_n`$, with $`𝖯`$ evaluated as a sum of monomials, against the reduced system (3.21). NLS and KdV with a cubic toy function in the place of $`V_3`$; Benjamin–Ono exactly, also with low modes present. The differences of the scaled actions are between $`6\cdot10^{-12}`$ and $`3\cdot10^{-6}`$. This tests the signs, the time directions, Lemma 3.5 and Step 2 of Proposition 6.3.
8. `reader_numbers.py`: the numbers in Sections 4.10, 5.3 and 6.5. `second_derivations.py`: the constants in Section 5.

---

## 8. Comparison with the notes (made after the audit)

Section 2 is Section 34 of Part 6 with the changes of Section 48 of Part 9 worked in; all constants agree. New are the lower bound for $`\sigma_1`$, and that the proof is written out with the weights, where the notes give a list of six changes. The proof of Lemma 2.2 is that of 34.7 in the notes, which was added after my audit of Part 6; it is taken over correctly. The exponents in Section 3.3 are larger than in the notes, as the Provenance says.

## 9. What was not checked

- The quotations from the literature and the bibliography.
- Lemmas 4.1 to 4.7 and Steps 1 to 5 of Proposition 4.5 only as a reader. Step 6 (the contour integral) I read line by line once, taking the earlier steps as given; I found no error.
- I did not use the programs in the public folder `checks`.
