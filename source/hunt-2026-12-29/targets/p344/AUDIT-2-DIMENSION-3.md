*Written by an independent AI agent (Grok Bot using Grok Build) about the text in `NOTE-DIMENSION-3.md` of this folder (the published file has an additional heading with the corrections, so its line numbers are shifted). This report covers Sections 6 to 10 and Appendix A. See `AUDIT-1-DIMENSION-3.md` and `AUDIT-3-DIMENSION-3.md` for the rest. The programs are in `checks-dimension-3/audit-2`. No human has checked the proof or this report.*

*Display version of 31 December 2026: the formulas are written in the form that GitHub shows without damage. The content is unchanged.*

# Referee report B: loss-free ℓ<sup>2</sup> decoupling for the paraboloid in 𝐑<sup>3</sup>, 2 ≤ p < 4

**Object.** `NOTE-DIMENSION-3.md`, version 1, sha256 `bb865e99fca3f41c3dac240e60213e0bdebab9686028d96d11cbd3a90fa2d890` (checked).
**My part.** Sections 6–10 and Appendix A. **Date.** 30 December 2026.
Line numbers and notation are those of the file. The proof was written by an AI system; I treated it like any other submission.

## 1. Verdict

**VALID WITH MINOR FIXES**

* Every statement of my part is correct and completely proved: Lemma 6.1, Theorem 7.1 with Appendix A, Proposition 7.2, Section 8 with Lemma 8.1, Theorem 9.1, Theorem 2.5.
* The fixes are editorial and short. No statement, exponent or constant changes.
* I found no hidden logarithm and no hidden power of the number of scales or caps. No constant depends on $`\rho`$, $`\Lambda`$, $`K`$, the number of caps, the functions or $`\alpha`$.
* I also read Sections 1–5 and Appendix B completely and found no error there. Together with my part they prove Theorem 1. For those sections the two other reports have priority.

## 2. Findings

| No. | Place | What is wrong | How serious | Correction |
|---|---|---|---|---|
| F1 | Proof of Prop. 7.2, line 526 | $`𝐧=e_i+2C_ig_n`$ is built with the *centre* $`g_n`$ of the cube $`\varkappa_n`$. The plate, $`\lvert y\rvert_n`$ and $`w_n`$ need $`c\le\lvert𝐧\rvert\le C`$. This is not said, and for $`r_-\in\{1,\frac12\}`$ the centre is not small. | Minor; the bound is true. For $`r_-=1`$: $`\lvert𝐧\rvert^2\ge(1-C_i)^2+2C_i^2\ge\frac23`$. For $`r_-=\frac12`$: the $`i`$-th component is $`\ge\frac12`$. For $`r_-\le\frac14`$: $`\lvert𝐧-e_i\rvert<1`$, in fact $`<\frac12`$. | "Let $`g_n`$ be the label of one of the caps of $`F_n`$." Then $`\lvert𝐧-e_i\rvert\le4\kappa`$ and $`\lvert g-g_n\rvert\le Cr_-`$ as before. Nothing else changes. |
| F2 | Section 1 (lines 23–25) and Section 11 (line 718) | The closest known result is not stated. K. Yang, arXiv:2612.31158v1, Theorem 1.5, is the lattice case of Theorem 1. The text only says that this paper treats tori. | Credit and novelty, no mathematical effect. Needed before the text is circulated. | Add: "For lattice points and constant amplitudes the estimate is due to Yang: $`\int_{𝐓^3}\lvert\sum_{k\in𝐙^2}a_ke(k\cdot x-\lvert k\rvert^2t)\rvert^p\le(1+\frac{32}{4-p})\lVert a\rVert_2^p`$ for 2 ≤ p < 4, and the order $`\frac1{4-p}`$ is sharp. Theorem 1 extends this to arbitrary separated caps and arbitrary functions." |
| F3 | Section 11, line 719 | "X. Du, arXiv:2612.14426v1" | Typo | J. Du |
| F4 | Heading of Theorem 7.1, line 509 | Theorem 1.2 of Lai and Xu is for complex-valued functions. | Wording | "Hilbert-valued version of Theorem 1.2 of Lai and Xu; the extension is in A.1." One can add the second proof by Oliveira and Ramos, arXiv:2612.38022v1, Theorem 1.3. |
| F5 | Section 11, "New here" (vi) | Lemma 6.1 uses the heat flow method of Bennett, Carbery and Tao, which is not cited. | Credit | Cite it, together with Tao, arXiv:1907.11342v2, Theorem 1.12 (averaged multilinear restriction by heat flow). That theorem is global and above the endpoint. Lemma 6.1 is local and below it ($`a'<\frac12`$), and does not follow from it. |
| F6 | Section 9.2, lines 637–655 | Prop. 5.1 is stated for waves "of the special system" and is applied to normalised pieces of $`\hat F_i,\hat F_k`$. | Clarity | Add: "The $`\hat F_i`$ and their partial sums are again waves of a special system with the same $`s,B,C_i,T,\zeta_i^\omega`$ and labels." |
| F7 | Lines 794 and 888 | Two superfluous conditions: the factor $`A`$ in the bound for $`\sum_{𝒢}w`$; "$`b_2`$ is small" for $`D\cdot BD'\ge c`$ (one has $`D\cdot BD\ge D_3^2`$). | Harmless | None needed |
| F8 | Section 9.3, lines 680–684 | Nothing is wrong. The step can be shortened. | Optional | See Section 5: $`c_4`$ and the cases (A1), (A2), (B) are not needed. |

## 3. My part, step by step

I derived each display again. These are the points on which the proofs depend.

### (a) Lemma 6.1: correct

* With $`X_i=\nabla\log v_i`$ and $`V=\prod v_i^{a'}`$ one gets $`(\partial_\sigma-\Delta)V=V\sum_mQ(X_{1m},X_{2m},X_{3m})`$ and $`Q(X,Y,0)\ge a'(1-2a')(X^2+Y^2)`$. So $`Q\ge c\sum_iX_{im}^2-CX_{mm}^2`$: in the direction $`e_m`$ only the family $`m`$ is bad.
* By Lemma 3.4, $`X_{mm}^2\le C\mu^2\big(\sum_\ell|\nabla\varphi_{m\ell}|^2+|X_m|^2\big)+Cw_{0,m}^2`$. The correction term contributes $`\eta\sum|\nabla\varphi|^2-C\eta\sum|X_i|^2`$. One chooses $`\eta`$ first and then $`\mu`$. Both are absolute constants.
* So $`(\partial_\sigma-\Delta)\Psi\ge-2Cw^2\Psi`$, and $`e^{2Cw^2\sigma}P_{t-\sigma}\Psi(\sigma)(x)`$ is non-decreasing at *every* $`x`$. Fatou's lemma ($`\sigma\to0`$) and continuity ($`\sigma\to t`$) give the two ends.
* Pruned functions (Case 3) are allowed. The identity (2.2) holds for all $`z,z'\in𝐑^3`$, and the cut-offs $`c_{i,Q}(x)`$ are scalar, so $`\gamma^\omega`$ and $`c^\omega`$ stay the same.

### (b) Theorem 7.1 and Appendix A: correct

* *Hilbert values.* $`𝐄|\sum_m\gamma_m\langle v,e_m\rangle|^4=2|v|^4`$ for complex Gaussians, then Minkowski's inequality in $`L^2(d𝐏)`$. The supports must not depend on the component. In Section 7 this holds after multiplication with $`e(\zeta_i^\omega\cdot x)`$, by (S2).
* *Lemma A.1.* $`𝖣𝖧=-V`$, and at a maximum of $`F-2U_0𝖧`$ one has $`0\ge U_0(V-1)`$.
* *(A.2).* $`𝖣w=w[x_i\cdot x_l+x_j\cdot x_k-\frac14|b_i-b_j-b_k+b_l|^2]`$ is the parallelogram identity. The two Plancherel representations give $`T_{ijkl}+T_{ikjl}`$ and $`4\,\mathrm{Re}\int𝒰\bar{𝒲}\ge-\int|𝒰-𝒲|^2`$, and $`|n_h\cdot d|\le A`$ on $`\mathrm{supp}\,u_{ij}`$.
* *Lemma A.2.* $`S_d`$ is subtracted in one integral and added in the other. This is allowed because the two integrals in (A.1) are equal. The bounds are $`\|S_h-S_d\|\le2A/D`$ and $`\|S_h+S_v\|\le2A/(|h||v|)`$ with $`|h|\ge D/2`$, $`|v|\ge3A`$.
* *(A.6).* $`|d\cdot e|\le CAD`$ puts $`e`$ into a strip of width $`CA`$ and length $`CD`$. The symmetrisations $`j\leftrightarrow k`$ and $`(i,j)\leftrightarrow(k,l)`$ are used correctly.
* Up to the power of $`A`$ the result is Theorem 1.2 of Lai and Xu.

### (c) Proposition 7.2: correct (with F1)

* The spectrum of $`F_n`$ lies in a translate of the plate, by Lemma 2.6(b) and (2.2), and $`F_n^*`$ varies slowly. Where $`F_n^*=\Lambda_1T_n`$, $`\Lambda_1>1`$, one gets $`1-c_n\le C\Lambda_1^{-17/4}`$. So $`|(1-c_n)F_n|\le CT_n`$ everywhere.
* (a) $`T_n^{4-p}m_n^{q-1}=\alpha^{(1-c_{\rm cut})(4-p)}m_n`$ and $`\sum_n(m_nE_n)^{1/2}\le E(F)^{1/2}`$. So the sum over $`n`$ costs nothing, and $`1+\log N\le C\log\alpha`$.
* (b) $`T_n^{2-p}m_n^{q-1}=\alpha^{-(1-c_{\rm cut})(p-2)}`$. (c) The distance to $`\varkappa_n`$ is at most $`8\lambda r_-+c_{10}\kappa r_-\le\frac18r_-`$.
* The change to the paraboloid by (S2) uses $`|ℒu|\ge\sigma b_*^2|u|`$, so $`A_1,M_1`$ depend on $`p`$ only.

### (d) Section 8: correct

* (8.1)–(8.3) hold for all $`p\in(2,4)`$ with the margin $`4c_1`$. I checked this in exact rational arithmetic (Section 7).
* For each direction at most $`\beta^{-1}`$ slabs are used. By Lemma 2.6(a) each intersection of two slabs has its labels in a ball of radius $`Cr`$. This gives $`C\alpha^{2c'+10}`$ cubes.
* *$`I`$-blocks.* There are at most $`C\alpha^{\varepsilon_I}`$. All sets in the changing parts are monotone in $`r`$, so Lemma 3.3 bounds the supremum over the block without a factor. Each $`\theta`$ is in at most two sets $`Ch_{i,I}`$.
* *$`B`$-blocks.* At a side event $`M_{r/2}\le\frac12M_r`$. So there are at most $`C\log\alpha`$ proper side events per cap and at most $`C\alpha^{\varepsilon_B}\log\alpha`$ blocks. $`Ti_{i,b}`$ has mass $`\le C\alpha^{-3}`$. (8.6) is an exact partition for each $`r\in b`$, also for $`r>r_0`$.
* *Lemma 8.1.* Off $`ℰ`$ four error terms are each below $`\frac18\alpha^{1-c_0}`$. The sum over the blocks uses $`\sum_bE(F_{i,Ps_{i,b}})\le C\log\alpha\,E`$ and (8.2).

### (e) Section 9: correct

*Stopping time.* $`P_{t_0}|\hat F_i|^2(x)\ge\alpha^{2-4c_0}`$, and $`P_t|\hat F_i|^2\le C`$ for $`t\ge\frac1{16}s^{-2}`$. So $`t(x)`$ exists and is at most $`\frac14s^{-2}`$. (9.2) follows from (H1). As $`t(x)`$ is a power of 4 and takes finitely many values, "there is $`t`$" can be restricted to powers of 4 in the applications, and all sets are measurable.

*Case I.*

* The good windows have total mass $`\ge c\alpha^{-c_5-c_6}`$, for $`F`$ and for $`G`$. This gives (9.4), with weights $`m_{𝗐}m_{𝗐'}`$ of total sum $`\le4`$ and not with a number of pairs.
* The three exceptional sets are admissible after summation over the $`I`$-blocks, by (8.1).
* $`8^{-k_1}\ge c\alpha^{-c_5/2}`$, because $`H-3\ge6(c_5+c_6)/c_5`$.
* All hypotheses of Proposition 5.1 hold as stated: $`i\in\{1,3\}`$, $`k\ne i`$, $`j`$ the third index; label cubes of side $`r_0\le\alpha^{-1}`$; $`s/8\le r_+\le\alpha^{-1}`$; $`\beta'=2\beta/m_{𝗐}\le2\alpha^{-c'-1}\le\alpha^{-c'}`$; $`\lambda=\alpha^{2-2c_5}`$; masses 1; the same time $`4^{k_1}t\ge r_+^{-2}`$ for both functions.
* The sum over the blocks needs $`\varepsilon_I+2c_5+2c_6<c_b`$, which is in (8.1).

*Case II.*

* $`w_b=C_{12}r_-^2`$ fits all pieces of $`G_i^{r_l}`$, and $`w_b^2t_l\le C`$ because $`r_-\le r_l\le1`$. Lemma 3.5 is used with cubes of side $`r_+\ge r_l`$.
* (9.6) loses $`\alpha^{6a'c_0}\le\alpha^{3c_0}`$. The ranges are $`c\alpha^{-2c_0}\le K_i\le\alpha^{c_5}`$ for $`i=1,3`$ and $`c\alpha^{-2c_0}\le K_2\le8\alpha^{c_3}`$, and some $`K_i>\alpha^{c_3}`$.
* (C1) and (C2) follow from the maximal theorem. (C3) follows from the weak type $`(1,1)`$ inequality and Proposition 7.2(b), and it is *linear* in $`K_i`$. The function $`V_{b,i}`$ depends on the block only, so one maximal function per block is enough.
* In (A1), (A2), (B) all exponents are $`\le-p-2c_1`$. This absorbs the $`C\log^3\alpha`$ classes. The factor $`\alpha^{\varepsilon_B}\log\alpha`$ for the blocks is already contained in (C3).

### (f) Section 10 and the order of the constants: correct

* The three regions cover everything, and the sum over $`\alpha=2^\nu A_0'`$ is geometric. $`K`$ appears with the factor $`CA_0'^{-c_1}`$, and $`K<\infty`$.
* The order is $`b_*(p)`$, then $`\kappa`$, $`\sigma`$, then $`\varepsilon,\lambda`$, and $`\Lambda`$ last. $`\mu`$ is absolute and $`H`$ depends on exponents only. There is no circle.
* $`p<4`$ is used in three places: the gain $`c_{\rm cut}(4-p)`$ in Section 7, $`c_\nu=(2-q)/100>0`$ in Section 5, and $`(r-1)p/r<2`$ for $`r=2`$ in Appendix B. All three gains vanish as $`p\to4`$, as they must.

## 4. Where a logarithm could hide

| Sum or supremum | Number of terms | Paid by |
|---|---|---|
| scales in Case I | $`\le C\alpha^{\varepsilon_I}`$ blocks | the gain $`\alpha^{-c_b}`$ and (8.1) |
| supremum over $`r`$ in a block | not bounded | Lemma 3.3 for monotone sets, no factor |
| $`B`$-blocks; proper side events | $`\le C\alpha^{\varepsilon_B}\log\alpha`$; $`\le C\log\alpha`$ per cap | (8.2), (8.3) |
| pairs of windows $`𝗐,𝗐'`$ | $`\le C\alpha^6`$ | the weights $`m_{𝗐}m_{𝗐'}`$ |
| label cubes in Theorem 7.1 | $`N\le\alpha^C`$ | $`c_{\rm cut}(4-p)`$ |
| values of $`t(x)`$ | not bounded | disjoint balls and maximal functions |
| classes of $`(K_1,K_2,K_3)`$ | $`\le C\log^3\alpha`$ | the margin in (8.3) |
| levels $`\alpha`$ | infinite | the geometric series of $`\alpha^{-c_1}`$ |
| scales in Lemma 4.1 and Appendix B | not bounded | in each layer a label lies in a set $`A_-`$ at most once, and $`\sum x_A\le\log2+\frac12`$ |

Each logarithm is one of the level $`\alpha`$, never of $`1/\rho`$ or of the number of caps.

## 5. Second derivation of the critical step

I consider the end of Case II the critical step. It is what extends the range from $`p<3`$ (or slightly more) to $`p<4`$.

**The step without $`c_4`$ and without (A1), (A2), (B).** Fix a dyadic class of $`(K_1,K_2,K_3)`$.

1. The bound (C3) holds in *every* class. If $`K_i\ge\frac12\alpha^{c_5}`$, then (C1) gives $`\sum|B_l|\le C\alpha^{-p+qc_3}KE\le CK_i\alpha^{-p}KE`$, because $`qc_3=qc_5/8<c_5`$.
2. Let $`𝗀=c_{\rm cut}(p-2)+2\varepsilon_B`$. The definitions give $`𝗀=qc_{\rm cut}<c_3/128`$. By (C3) for $`i=1,3`$, by (C2), and by $`\min(X_1,X_2,X_3)\le X_1^{7/16}X_3^{7/16}X_2^{1/8}`$,

   $`\displaystyle S_{cl}\le C\alpha^{-p+3c_0+\frac78𝗀}\,(K_1K_3)^{-e_1}K_2^{-e_2}\,KE,\qquad e_1=a'-\tfrac7{16}=\tfrac{255}{4096},\quad e_2=a'-\tfrac q8>\tfrac{1023}{4096}>e_1 .`$
3. All $`K_i\ge c\alpha^{-2c_0}`$, and one of them is $`>\alpha^{c_3}`$. So the product of the powers of the $`K_i`$ is at most $`C\alpha^{-e_1c_3+c_0}`$.
4. Here $`e_1c_3>0.062\,c_3`$, $`\frac78𝗀<0.007\,c_3`$ and $`c_0\le2^{-15}c_3`$. So $`S_{cl}\le C\alpha^{-p-2c_1-0.055c_3}KE`$ for all $`p\in(2,4)`$. $`\square`$

**What the step means.** Consider the exact model, in which $`|F_i|^2`$ does not depend on $`x_i`$ and $`c_0=0`$.

* The bad set fills at most the fraction $`(K_1K_2K_3)^{-1/2}`$ of a ball. In this model Lemma 6.1 holds even with $`a'=\frac12`$, and two applications of the Cauchy–Schwarz inequality prove it. For a product probability measure $`\gamma`$ and $`f_i\ge0`$ independent of $`x_i`$,

  $`\displaystyle \int f_1^{1/2}f_2^{1/2}f_3^{1/2}\,d\gamma\le\prod_i\Big(\int f_i\,d\gamma\Big)^{1/2}.`$
* The maximal theorem bounds the total measure of the balls by $`CK_i^q\alpha^{-p}KE`$. Pruning improves this to $`CK_i\alpha^{-p}KE`$, up to small powers of $`\alpha`$.
* Suppose that pruning is available for $`\tau`$ of the three families. Then these bounds together give a gain exactly when $`\frac\tau2+\frac{3-\tau}{2q}>1`$. For $`\tau=0`$ this is $`p<3`$, for $`\tau=1`$ it is $`p<4`$, and for $`\tau=2`$ it always holds.

The proof has $`\tau=2`$, namely the tight families 1 and 3. So this step has room to spare. In Case II the condition $`p<4`$ enters only through the pruning, in Proposition 7.2(a).

## 6. Attempts to break the theorem

* **Full lattice, constant coefficients, in-phase points.** For $`\|a\|_2=1`$ on $`\{-N,\dots,N\}^2`$, $`8\le N\le128`$, I find $`0.32\le\alpha^4|\{|f|>\alpha\}|\le0.38`$ at every dyadic level $`4\le\alpha\le N`$. So all levels count equally at $`p=4`$, which is the known logarithm, and the sum is geometric for $`p<4`$. In the test of Lemma 6.1 on in-phase lattices the two sides agree within a few per cent, so a loss in that lemma would be visible there.
* **Caps on a line, a parabola or a circle; random signs; 2 and 8 bushes; Gaussian profile; sum of several scales.** On $`𝐓^3`$ with $`N=8`$ all these give smaller ratios $`\|F\|_p/\|a\|_2`$ than the full box. For random signs this is clear in general: $`\|(\sum|f_c|^2)^{1/2}\|_p\le(\sum\|f_c\|_p^2)^{1/2}`$ for $`p\ge2`$, so Kakeya-type examples do no harm.
* **Many scales at one place.** The stopping time selects one scale per point, and the balls are disjoint. For a single wave the sum over all scales is carried by the tree (Lemma 4.2).
* **A direct counterexample to Theorem 9.1.** It cannot exist unless Theorem 1 fails for some exponent below 4. By Chebyshev's inequality the restricted inequality at an exponent $`p'\in(p,4)`$ with $`p'(1-c_0)\ge p+c_1`$ gives Theorem 9.1. Proposition 5.1 follows a posteriori in the same way.
* **Different phases in each component.** (2.2), Lemma 3.4 and (4.3)–(4.5) are used for a fixed component and integrated afterwards. The dependence of $`\zeta_i^\omega`$ on $`\omega`$ is removed before Theorem 7.1 is applied.
* **Tensor powers.** A product of examples does not live on the paraboloid in 𝐑<sup>3</sup>, so losses cannot be amplified in this way.

## 7. Computations

Numerical evidence is not proof, and nothing above depends on it. Only the first two items are exact.

| Script | Content | Result |
|---|---|---|
| `check_exponents.py` | exact (Bernstein coefficients in $`q-1`$): (8.1)–(8.3) with margin $`4c_1`$, exponents of 9.1 and of Section 5, all $`p\in(2,4)`$ | all hold |
| `check_second_derivation.py` | exact: the exponents of Section 5 above | all hold |
| `check_appendixA.py` | derivative formula, (A.2), (A.4), Lemma A.2 for random finite spectra | no failure |
| `check_lemma61.py`, `check_lemma61a.py` | evolution identity and quadratic form of Lemma 6.1 | identity holds to $`10^{-15}`$; the form is positive for $`\eta=\mu=10^{-5}`$ and not for $`\eta=\mu=10^{-3}`$, so the smallness is really used |
| `check_lemma61_lattice.py` | Lemma 6.1 for $`N\times N`$ lattices, $`N\le16`$: in phase, random, signs, Gaussian | left side/right side $`\le1.022`$ (Monte Carlo error included), no growth in $`N`$ |
| `check_section8_sim.py` | bookkeeping of Section 8 for random multi-scale label masses | all partitions, monotonicities and counts hold |
| `check_torus_const.py` | $`\int_{𝐓^3}\lvert f\rvert^p`$ for the full box $`\{-N,\dots,N\}^2`$, $`\lVert a\rVert_2=1`$ | table below |
| `check_torus_extremals.py` | local maximisation of $`\lVert F\rVert_p/\lVert a\rVert_2`$ for $`N\le8`$; special sets | for $`N=8`$ at most 1.8 % above the box |

| $`N`$ | 8 | 16 | 32 | 64 | 128 |
|---|---|---|---|---|---|
| $`p=3`$ | 1.787 | 1.816 | 1.831 | 1.838 | 1.842 |
| $`p=3.5`$ | 2.859 | 3.026 | 3.146 | 3.232 | 3.293 |
| $`p=3.8`$ | 4.094 | 4.570 | 4.993 | 5.365 | 5.692 |
| $`p=4`$ | 5.392 | 6.348 | 7.322 | 8.306 | 9.296 |

At $`p=4`$ the increment per doubling of $`N`$ stays close to 1. For $`p<4`$ the increments decrease geometrically.

## 8. Earlier or simultaneous proofs

I know of no earlier or simultaneous proof of ℓ<sup>2</sup> decoupling with a constant for the paraboloid in 𝐑<sup>3</sup>, for any $`p\in(2,4)`$, outside this project. I searched arXiv, Hexagon, Zenodo and the web on 30 December 2026. I also went through the titles in the recent arXiv listings of math.CA, math.AP and math.NT up to 29 December.

| Source | What I read | Relation |
|---|---|---|
| K. Yang, arXiv:2612.31158v1 (18 Dec 2026) | Sections 1 and 5, parts of 2 | Theorem 1.5 and Prop. 5.12: the lattice case, 2 ≤ p < 4, with the sharp order $`\frac1{4-p}`$. The method (residue classes modulo 3) does not apply to general separated sets. |
| Lai, Xu, arXiv:2612.26385v1 (16 Dec 2026) | all | Theorem 1.1: loss of order $`(1+\log N)^{1/4}`$ at $`p=4`$. Theorem 1.2: the $`L^4`$ inequality of Appendix A. |
| Oliveira, Ramos, arXiv:2612.38022v1 (22 Dec 2026) | all | Second proof at $`p=4`$ (Theorem 1.3, Corollary 1.4). Conjecture 1.1 contains the range 2 ≤ p < 4 for 𝐑<sup>3</sup>; this is what the audited theorem proves. |
| Bourgain, Demeter, arXiv:1403.5335v3 | Section 1 | (1)–(3). The deduction of (3) with a constant from Theorem 1 in the audited text is correct. |
| Tao, arXiv:1907.11342v2 (1 Jan 2020) | introduction, statements | See F5. |
| J. Du, arXiv:2612.14426v1 (9 Dec 2026) | statements | Parabola in $`𝐑^2`$, $`2\le p<6`$, with a constant. |
| Z. Wang, Hexagon 2612.09439v2 (27 Dec 2026) | abstract | Flat tori $`𝐓^d`$, $`2<p<2+2/d`$. |
| J. Du, arXiv:2612.33886v1; Wei, arXiv:2612.43362v1; Xu, Yang, Zhang, arXiv:2612.46708v1 | abstracts | Parabola at $`p=6`$; tori at the endpoint; quintic equation on the circle. |

*Yang's theorem as a special case.* Take $`\rho=\frac1{2N}`$, $`c=\frac{k+(N,N)}{2N}`$ and $`f_c=a_ke(x'\cdot c+x_3|c|^2)\varphi(\epsilon x)`$, and let $`\epsilon\to0`$. This also shows $`C(p,L,A_0)^p\ge\frac c{4-p}`$ for $`3\le p<4`$, which makes the remark on the growth of the constant in Section 11 of the text precise.

## 9. Limits of this report

* I read Sections 1–10 at least four times and Appendices A and B at least three times. There is no verification by a proof assistant.
* I did not compute explicit constants, as instructed.
* I did not read the project's note, `AUDIT_OF_NOTE.md` or the output of other agents. So I cannot confirm the credits given to the note.
* The shell reported one numerical run (`check_torus_extremals.py`) as aborted at the start although it was running. I restarted it once and it finished. Its rows for $`N\ge128`$ use random samples and are noisy; the table above is from the regular grid.
* `check_lemma61.out` prints "False" for its part (a). There the computer algebra system did not simplify a difference to zero. `check_lemma61a.py` replaces this by a numerical comparison, which agrees.
