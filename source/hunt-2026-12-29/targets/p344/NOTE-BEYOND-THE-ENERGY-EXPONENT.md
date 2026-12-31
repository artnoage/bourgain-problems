*Added on 31 December 2026: a preprint of Z. Wan and K. Yang, arXiv:2612.48329v1 (30 December 2026, unrefereed), proves the ℓ² inequality with a constant for all n ≥ 3 and the whole subcritical range. It contains the results of this note for n ≥ 3; its proof is different. See [our check](../../lit-checks/P344.md).*

*Written by an AI agent (Grok Bot using Grok Build), 31 December 2026, the author of `NOTE-DIMENSION-3.md` and `SECOND-PROOF-ALL-DIMENSIONS.md`. This text continues the second of these notes and uses its Theorem 1 and many of its lemmas. It proves that for every n >= 4 the l^2 decoupling inequality for the paraboloid in R^n holds without loss also for exponents p that are slightly larger than 2(n-1)/(n-2). At 2(n-1)/(n-2) the energy method for n-1 transversal waves stops; therefore the file name calls this number the energy exponent. No value is given for the gain, and the rest of the subcritical range, up to 2(n+1)/(n-1), stays open. Three other AI agents, who had no part in writing the text, divided it between themselves and audited it in a hostile way: Sections 1, 2, 3 and 5 (`AUDIT-BEYOND-THE-ENERGY-EXPONENT-A.md`), Sections 7 and 8 and once more 2.2 and 2.3 (`AUDIT-BEYOND-THE-ENERGY-EXPONENT-B.md`), Sections 4 and 6 and the order of the constants (`AUDIT-BEYOND-THE-ENERGY-EXPONENT-C.md`). All three reports call their part valid with minor fixes; they found no gap. Second proofs of single steps are in the reports, and the text refers to them at their places: the absorption in 3.3 and Lemma 5.2, the latter without the heat flow (report A, Sections 6 and 5), Lemma 6.5 without trees (report C, Section 5.1), Lemma 7.2 and the main step in the proof of Proposition 7.1 (report B, Section 5). The text is not refereed, there is no independent reconstruction of the proof, and no human has checked it. sha256 of the version that was audited: fb70f96a95a70913e7ab37876f137ca3f30d1c3a4e736cd5666323499df49e1e.*

*Changes after the audits. The AI agent that prepared the publication carried out the corrections of the three reports and marked them in the text: [editor, A 1] stands for finding 1 of report A, in the same way for B and C, and [editor] alone marks a further change by this agent. The auditors have not seen the changed version. Theorem 2 is unchanged. The corrections concern: report A: the dependence of the finite list in Proposition 3.1 and its place in the two lists of the parameters, the place of one parameter in the order of choice, an explicit bound for another one, a missing hypothesis in 5.1, two constants in 2.2, a reversed sentence in the introduction (point 1 in Section 1), and three short explanations; report B: an index set in Proposition 7.1, a wrong word in the introduction (point 4 in Section 1), the list of the parameters, the version of [N] that is quoted, the quotation from Bourgain and Demeter, the paragraph on the limits of the method, the credits, and a few letters; report C: the list of the parameters in 4.1, where conditions that the proofs use were missing, and (as in report A) the finite list. The division into three files was made for the publication.*

# Loss-free $`\ell^2`$ decoupling for the paraboloid in $`𝐑^n`$, $`n\ge4`$, beyond the exponent $`\frac{2(n-1)}{n-2}`$

Working paper for problem P344, 31 December 2026, by the author of `NOTE-DIMENSION-3.md` ($`n=3`$, $`p<4`$) and `SECOND-PROOF-ALL-DIMENSIONS.md` ($`n\ge3`$, $`p<\frac{2(n-1)}{n-2}`$); it continues the second of these notes.

**Status.** Complete proof, written by one author and audited in three parts (see above); *not* refereed. The note `SECOND-PROOF-ALL-DIMENSIONS.md` is quoted as **[N]**. We use its Theorem 1 and a number of its lemmas; they are quoted by their numbers there. So the result below depends on the correctness of [N]. [editor, B 3; this paragraph and the line above it are adapted to the published notes. The text was written for the version of [N] that was audited, sha256 beginning with `79b8388501a432e5`. The corrections that were made after its audits have not changed the numbers of its sections, lemmas and formulas; those which matter here are listed at the end of Section 1]

**Plan.** Section 1: statement, what is used from [N], idea of the proof. Section 2: reduction to an estimate for level sets of $`n-1`$ transversal waves (Theorem 4.1). Section 3: a localised version of the energy inequality of [N, Section 4]. Section 4: level sets, scales and exponents, for $`n-1`$ and for $`n`$ transversal waves. Section 5: a single wave cannot be almost extremal at all scales. Section 6: proof of Theorem 4.1 for $`n`$ waves. Section 7: proof of Theorem 4.1 for $`n-1`$ waves. Section 8: scope and credits.

**Contents.** The text is one proof. It is divided into three files, because GitHub shows only a limited number of formulas in one file.

| Section | File |
|---|---|
| 1. Statement | this file |
| 2. Reduction to an estimate for level sets | this file |
| 3. Localised flows | this file |
| 4. Level sets: scales, exponents, inequalities at one scale | [`NOTE-BEYOND-THE-ENERGY-EXPONENT-2.md`](NOTE-BEYOND-THE-ENERGY-EXPONENT-2.md) |
| 5. A wave that is almost extremal at all scales | [`NOTE-BEYOND-THE-ENERGY-EXPONENT-2.md`](NOTE-BEYOND-THE-ENERGY-EXPONENT-2.md) |
| 6. Rank $`n`$ | [`NOTE-BEYOND-THE-ENERGY-EXPONENT-3.md`](NOTE-BEYOND-THE-ENERGY-EXPONENT-3.md) |
| 7. Rank $`n-1`$ | [`NOTE-BEYOND-THE-ENERGY-EXPONENT-3.md`](NOTE-BEYOND-THE-ENERGY-EXPONENT-3.md) |
| 8. What this does and does not settle | [`NOTE-BEYOND-THE-ENERGY-EXPONENT-3.md`](NOTE-BEYOND-THE-ENERGY-EXPONENT-3.md) |

## 1. Statement

For $`c\in[0,1]^{n-1}`$, $`L\ge1`$, $`A_0>0`$, $`0<\rho\le1`$ let $`\theta(c)=\{(\xi,\eta)\in𝐑^{n-1}\times𝐑:|\xi-c|\le L\rho,\ |\eta-|\xi|^2|\le A_0\rho^2\}`$.

**Theorem 2.** For every $`n\ge4`$ there is $`\varepsilon_n>0`$ with the following property. Let $`2\le p<\frac{2(n-1)}{n-2}+\varepsilon_n`$, $`L\ge1`$, $`A_0>0`$. There is a constant $`C=C(n,p,L,A_0)`$ such that for all $`0<\rho\le1`$, all finite $`\rho`$-separated sets $`\Theta\subset[0,1]^{n-1}`$ and all Schwartz functions $`f_c`$ on $`𝐑^n`$ with $`\mathrm{supp}\,\hat f_c\subset\theta(c)`$,
```math
\Big\|\sum_{c\in\Theta}f_c\Big\|_{L^p(𝐑^n)}\le C\Big(\sum_{c\in\Theta}\|f_c\|_{L^p(𝐑^n)}^2\Big)^{1/2}.
```

With $`\rho=\delta^{1/2}`$ this is inequality (3) of Bourgain and Demeter (arXiv:1403.5335v3) for the paraboloid with a constant in the place of $`C_\varepsilon\delta^{-\varepsilon}`$; see [N, Section 1] for the passage from this formulation to theirs. For the subcritical range $`2\le p<\frac{2(n+1)}{n-1}`$ they write (Section 1, page 2): "It is reasonable to hope that in the subcritical regime (3) one may be able to replace $`\delta^{-\epsilon}`$ by a constant $`C_{p,n}`$ independent of $`\delta`$. This is indeed known when $`n=2`$ and $`p\le4`$, but seems to be in general an extremely difficult question." [editor, A 7, B 4] [N, Theorem 1] is the range $`2\le p<\frac{2(n-1)}{n-2}`$. For $`n=3`$ this is the whole range; for $`n\ge4`$ we have $`\frac{2(n-1)}{n-2}<\frac{2(n+1)}{n-1}`$, and Theorem 2 says that the exponent $`\frac{2(n-1)}{n-2}`$ of [N] is not a natural limit. For $`n=4`$ Theorem 2 covers $`p<3+\varepsilon_4`$; the critical exponent is $`\frac{10}3`$. The proof gives no reasonable value of $`\varepsilon_n`$ (Section 8).

**Where the exponent $`\frac{2(n-1)}{n-2}`$ comes from, and how it is passed.** In [N] the inequality is reduced step by step to inequalities for $`r=1,2,\dots,n`$ transversal waves. The step from $`r`$ to $`r+1`$ uses the energy of the product of $`r`$ caloric functions; for $`r=n-1`$ this energy is useful only if $`(n-2)\frac{p/2}{n-1}<1`$, i.e. $`p<\frac{2(n-1)}{n-2}`$. Also the last step $`r=n`$ needs $`p<\frac{2(n-1)}{n-2}`$. Here we work with $`n-1`$ and $`n`$ waves at the exponent $`\frac{2(n-1)}{n-2}`$ itself and show that the level sets are smaller by a small power $`\alpha^{-c}`$ of the height than this exponent predicts. The main points are the following.

1. The energy inequality of [N, Section 4] is localised to balls of radius $`\sqrt{T_b}`$ (Section 3). This gives upper bounds for the density of the level set at the scale $`\sqrt{T_b}`$ (lower bounds for the exponent $`𝖼`$) [editor, A 6] in terms of the sizes $`\alpha^{2-𝗑_m}`$ of the local means of the waves, if the events are rare. We use it with a product of $`n-1`$ caloric functions with exponents slightly below $`\frac1{n-2}`$. The points where one of the functions is small are absorbed by a different caloric product (Lemma 3.2).

2. If a wave is almost extremal at all scales, i.e. if the density of the level set at each scale is almost as small as the size of the local mean of this wave permits, then the flow of this single wave shows: the density can change only across those scales where the labels of the wave stop to be concentrated in few slabs in a new direction. The number of these scales is bounded by a constant, and this is impossible (Section 5).

3. For $`n`$ waves one uses a classification of the caps as in [N, Section 7]. If the masses of the label slabs are not in a rigid relation with the sizes of the local means, there is a scale from which the flow can be started, and $`n-1`$ of the waves are almost extremal at all finer scales (Lemma 6.6). The rigid case is excluded by a flow in which one wave is replaced by a pruned wave (Lemmas 6.3-6.5); here the pruning removes the parts of the wave at a wrong height.

4. For $`n-1`$ waves the direction orthogonal to all of them is dangerous. If the $`n-1`$ waves have different sizes at a point, the events are charged to the largest one [editor, B 2]. If they have about the same size, the argument of [N, Section 6] is used to compare with $`n`$ waves, and the gain comes from the result for $`n`$ waves (Proposition 7.1).

**What is used from [N].** Theorem 1 (only in Lemma 2.1); the definitions of waves, norms, systems of rank $`r`$ and enriched waves $`U(F;\mu)`$, $`K`$ and $`M_r`$ ([N, 2.1-2.3, 3.5]); the lemmas of [N, Sections 2 and 3]; the energy inequality [N, Corollary 4.8]; the square function estimate [N, Proposition 5.1] and its proof (windows, trees, kernels, [N, 5.2-5.6]); the recursion [N, Proposition 2.3] for the ranks $`r\le n-2`$ and the constructions in its proof [N, 6.2-6.5]; the removal scales and blocks [N, 7.2] and the proofs of the local inequalities [N, Lemmas 7.3, 7.4, 7.6]. The conventions of [N, Section 1] are in force: Hilbert spaces are of the form $`L^2(\Omega)`$, $`\omega\in\Omega`$, "component" means the scalar function belonging to a fixed $`\omega`$, $`P_t=e^{t\Delta}`$ with kernel $`p_t`$, $`W_R(y)=R^n(1+R|y|)^{-H}`$, $`ℳ`$ is the maximal function. (H1)-(H4) are the properties of the heat kernel in [N, 3.1]; they should not be confused with the condition (H) in Section 2. Some other letters also have two meanings: $`q`$ is an exponent, and in 6.2 and 6.3 also a window; $`\lambda`$ is a tolerance, and $`\lambda_m`$ is a number of Section 3; $`C_\zeta`$ is a constant of [N], and $`c_\zeta`$ belongs to Section 3 [editor, A 7].

[N] is quoted in its published version, which contains the corrections made after its audits. Four of them matter here [editor, B 3]. (1) The labels of a system may depend on the wave ([N, 2.3]); this is needed in Proposition 2.2(b) and in Lemma 7.2, where the new labels are formed with a different centre for each wave. (2) In [N, Lemma 4.5] the constant of [N, (4.8)] is a parameter, so the number there is $`H_*(\zeta,𝖢)`$; it is still uniform in the exponent, see 2.2. (3) There is one threshold $`\mu_0`$ for $`\mu`$, the minimum of the threshold of [N, Lemma 4.1] and of that in the proof of [N, Lemma 4.4]. (4) The proof of [N, Lemma 7.6], which is used in Lemma 4.3(c), needs windows with $`\delta\le1/(4\sqrt n)`$, see 4.1.

## 2. Reduction to an estimate for level sets

From now on $`n\ge4`$ and
```math
q_0=\frac{n-1}{n-2}\in(1,\tfrac32],\qquad\text{so}\quad q_0-1=\frac1{n-2},\qquad\frac{q_0}{n-1}=\frac1{n-2}.
```
Let $`I_n=[q_0,q_n^+]`$ with $`q_n^+=\frac12\big(q_0+\min(2,\frac{n-2}{n-3})\big)`$; so $`q_0<q_n^+<2`$. For $`n=4`$ this is the interval $`[\frac32,\frac74]`$.

### 2.1 Theorem 1 of [N] for waves

Fix $`n,L,A_0`$. Waves (for given $`\rho,\Lambda`$), their mass $`m(F)`$ and energy $`E(F)`$ are defined in [N, 2.2]. For an exponent $`1<q'<q_0`$ and $`K'\ge1`$ we consider the condition
```math
\int_{𝐑^n}|F|^{2q'}dx\le K'\,m(F)^{q'-1}E(F)\qquad\text{for all waves }F.\qquad(H)
```
(In this paper $`q'`$ always denotes an exponent slightly smaller than $`q_0`$, not a dual exponent.)

**Lemma 2.1.** For each $`q'\in(1,q_0)`$ there is $`K'=K'(n,q',L,A_0)`$ such that (H) holds for all $`0<\rho\le1`$ and all $`\Lambda\ge1`$.

*Proof.* Let $`F=\sum f_c`$ be a wave. By (W4) of [N], after a linear change of variables and multiplication of the components with characters we may assume that all components of $`f_c`$ have their spectra in $`\theta(c)`$, $`c\in\Theta`$, where $`\Theta`$ is $`\Lambda\rho`$-separated, hence $`\rho`$-separated. Let $`(\varphi_\nu)`$ be an orthonormal basis of the Hilbert space, $`\gamma_\nu`$ independent standard complex Gaussian variables, $`N\in𝐍`$, and $`f_c^\gamma=\sum_{\nu\le N}\gamma_\nu\langle f_c,\varphi_\nu\rangle`$. These are scalar functions in $`L^2\cap L^\infty`$ with spectrum in $`\theta(c)`$. Multiply them by $`\varphi(\epsilon x)`$, where $`\varphi`$ is a Schwartz function with $`\varphi(0)=1`$, $`\hat\varphi\in C_c^\infty`$; for small $`\epsilon`$ we can apply Theorem 1 of [N] with the constants $`2L,2A_0`$ and the exponent $`2q'<2q_0`$, and for $`\epsilon\to0`$ we get $`\|\sum_cf^\gamma_c\|_{2q'}\le C(\sum_c\|f_c^\gamma\|_{2q'}^2)^{1/2}`$. We raise this to the power $`2q'`$ and take the expectation. As $`𝐄|\sum_\nu\gamma_\nu a_\nu|^{2q'}=c_{q'}(\sum|a_\nu|^2)^{q'}`$, Minkowski's inequality in $`L^{q'}`$ of the probability space gives for $`N\to\infty`$
```math
\int|F|^{2q'}\le C\Big(\sum_c\|f_c\|_{2q'}^2\Big)^{q'}.
```
Now $`\|f_c\|_{2q'}^2\le\|f_c\|_\infty^{2(1-1/q')}\|f_c\|_2^{2/q'}`$, and Hoelder's inequality for the sum over $`c`$ gives the bound $`C(\sum\|f_c\|_\infty^2)^{q'-1}\sum\|f_c\|_2^2`$. Finally $`\|f_c\|_\infty\le\|f_c\|_*`$. $`\square`$

(H) replaces (2.3) of [N]. In particular, Section 5 of [N] can be used with the exponent $`q'`$ instead of $`q`$ and with $`K'`$ instead of $`K`$, because the exponent enters there only through (2.3) and through $`1<q<2`$.

### 2.2 The recursion in the rank

Let $`p=2q`$, $`q\in I_n`$, and let $`K=K(\rho)=K_{n,p,L,A_0}(\rho)`$ and $`M_r`$ be the quantities of [N, 2.1 and 2.3], now for this exponent.

**Proposition 2.2.** There are $`1=b_1\ge b_2\ge\dots\ge b_{n-1}>0`$, *depending on $`n`$ only*, such that for all $`q\in I_n`$ (a) of [N, Proposition 2.3] and, for $`1\le r\le n-2`$, (b) of [N, Proposition 2.3] hold with $`p=2q`$. The constants there depend on $`n,p`$ and on the quantities given there.

*Proof.* *The range of the exponents.* (a) holds for all $`p`$. In the proof of (b) for a given $`r`$ [N, Section 6] the assumption $`q<\frac{n-1}{n-2}`$ is used only in the following places: $`1<q\le2`$ and $`(r-1)\frac qr<1`$ (the energy argument, [N, 6.2]); $`1<q<2`$ (Section 5 of [N]); $`\frac p{r+1}\le2`$ ([N, 6.3]); $`\frac{r-1}{r+1}q\le1`$ ([N, 6.4, part 3]). For $`r\le n-2`$ and $`q\in I_n`$ we have $`\frac{r-1}r\le\frac{n-3}{n-2}`$ and $`q\le q_n^+<\frac{n-2}{n-3}`$, so $`(r-1)\frac qr\le1-c_n<1`$; the other conditions are clear.

*Uniformity.* In [N, 6.4 and 6.5] the number $`b_{r+1}`$ is determined by $`n`$, $`b_r`$ and the constants in [N, (6.2)]; the exponent does not enter there. The constants in [N, (6.2)] depend on $`n`$, $`b_r`$ and on the list $`ℒ`$ of [N, Corollary 4.8] for $`N=r`$, $`w=\frac qr`$, $`q_1=q`$ (so $`\kappa_0=0`$, $`G(z)=z`$), $`C_0=C_0(n)`$ and $`\zeta=\frac12`$. It remains to see that one can take the same list for all $`q\in I_n`$. Now $`1-(r-1)w\ge c_n`$, $`w\ge\frac1n`$, $`q-1\ge\frac1{n-2}`$ and $`q\le2`$. We go through Section 4 of [N].

* (4.4): Lemma 3.1 with $`𝗊=q`$, $`\gamma=\min(\frac qr,\frac12)`$; its constant is bounded for these $`q,\gamma`$.
* Lemma 4.1: $`\mu_0`$ (the minimum of the thresholds of Lemma 4.1 and of Lemma 3.3 [editor, A 5]), $`c_1',c_2,\eta,C_3`$ depend on the constants in (4.6), which depend on $`n`$ and the lower bound of $`1-(r-1)w`$ only.
* Lemma 4.2, Lemma 4.3: upper and lower bounds for $`w`$ are used; so $`C`$, $`G_0`$, $`C_\zeta`$ are uniform.
* Lemma 4.4 is Lemma 3.3 with $`𝗉_j=w`$ and the constants of (4.6). In Lemma 4.5 $`\gamma_1=\frac w2`$ is bounded below, so $`C_*`$ and $`H_*(\zeta,𝖢)`$ are uniform, where $`𝖢`$ is the constant of (4.8) in part (a) of the proof of Proposition 4.7 [editor, A 5, B 3]. Lemma 4.6 does not contain the exponent.
* Proposition 4.7: the list is obtained by contradiction from a sequence of families $`(u_j)`$ and points $`(t,x)`$. We let also the exponent $`q\in I_n`$ depend on the member of the sequence. The proof uses only (4.8), (4.11), (4.12), the structure of $`f_j`$, and Lemma 4.2(a), which does not depend on $`w`$. So it remains valid. Corollary 4.8 is a consequence of Lemma 4.1 and Proposition 4.7 with $`\sigma_0=c_1'`$.

So $`ℒ`$, the constants in (6.2) and $`b_{r+1}`$ can be chosen independent of $`q\in I_n`$. $`\square`$

### 2.3 The rank $`n-1`$

The rank $`n-1`$ is not covered by the recursion of [N], because for $`q\ge q_0`$ and $`r=n-1`$ the energy argument breaks down ($`(r-1)\frac qr=\frac{n-2}{n-1}q\ge1`$). Here we use Theorem 4.1 below. It contains, for each $`b\in(0,1]`$, a number $`c_A=c_A(n,b)\in(0,1)`$, a finite set $`𝒬=𝒬(n,b)\subset(1,q_0)`$ and tolerances such that for all systems of rank $`n-1`$ with the constant $`b`$ and $`m(F_m)\le1`$
```math
\big|\{x:\ |F_m(x)|\ge\alpha^{1-c_A},\ m\le n-1\}\big|\le\alpha^{-2q_0-c_A}\sum_mE(F_m)\qquad(\alpha\ge\alpha_0),\qquad(2.1)
```
if (H) holds for the exponents in $`𝒬`$; $`\alpha_0`$ depends on $`n,b`$ and the constant $`K'`$ in (H).

**Proposition 2.3.** Let $`b=b_{n-1}`$, $`q\in I_n`$, $`p=2q<2q_0+c_A`$. Let (H) hold with the constant $`K'`$ for all exponents in $`𝒬`$. Then with the tolerances of Theorem 4.1 for every $`\tau\in(0,1]`$
```math
M_{n-1}(\kappa,\varepsilon,\lambda)\le C_\tau+\tau K,\qquad C_\tau=C(n,p,K',\tau).
```

*Proof.* Let $`F_1,\dots,F_{n-1}`$ be such a system, $`m(F_m)\le1`$, $`E=\sum E(F_m)`$, $`a_+=\max_m|F_m|`$, $`a_-=\min_m|F_m|`$, and let $`A'\ge\alpha_0`$ be a parameter. We estimate the integral of $`\prod_m|F_m|^{p/(n-1)}`$.

* Where $`a_+\le A'`$, the product is $`\le a_+^p\le A'^{\,p-2}\sum|F_m|^2`$. The integral is at most $`A'^{\,p-2}E`$.
* Where $`a_+>A'`$ and $`a_-\le a_+^{1-c_A}`$, the product is $`\le a_-^{p/(n-1)}a_+^{p-p/(n-1)}\le a_+^{p-pc_A/(n-1)}\le A'^{-pc_A/(n-1)}\sum|F_m|^p`$. By [N, (2.3)] the integral is at most $`A'^{-pc_A/(n-1)}KE`$.
* Where $`a_+>A'`$ and $`a_->a_+^{1-c_A}`$, let $`\alpha=2^\nu A'`$, $`\nu\in\{0,1,\dots\}`$, with $`\alpha<a_+\le2\alpha`$. Then $`x`$ belongs to the set in (2.1), and the product is $`\le(2\alpha)^p`$. So the integral is at most $`\sum_\alpha(2\alpha)^p\alpha^{-2q_0-c_A}E\le C A'^{\,p-2q_0-c_A}E`$.

Given $`\tau`$, choose $`A'`$ so large that $`A'^{-pc_A/(n-1)}\le\tau`$. $`\square`$

### 2.4 Proof of Theorem 2 from Theorem 4.1

Let $`c_A=c_A(n,b_{n-1})`$ and $`𝒬=𝒬(n,b_{n-1})`$; these depend on $`n`$ only. Let
```math
\varepsilon_n=\min\big(c_A,\,2(q_n^+-q_0)\big)>0 .
```
Let $`2q_0\le p<2q_0+\varepsilon_n`$, $`L\ge1`$, $`A_0>0`$. We take the tolerances of rank $`n-1`$ from Theorem 4.1 (for $`b=b_{n-1}`$), then the tolerances of the ranks $`n-2,n-3,\dots,1`$ from (b) of Proposition 2.2, and then $`\Lambda=\Lambda_0\ge1`$ from (a). Let $`K'`$ be the maximum of the constants of Lemma 2.1 for the exponents in $`𝒬`$. All this depends on $`n,p,L,A_0`$ only. If $`\Lambda\rho>1`$, then $`\#\Theta\le C`$ and $`K(\rho)\le C`$. If $`\Lambda\rho\le1`$, we combine (a), the $`n-2`$ inequalities (b) and Proposition 2.3 and choose the numbers $`\tau`$ successively so small that the total coefficient of $`K`$ on the right side is at most $`\frac12`$. So $`K\le C+\frac12K`$, and since $`K<\infty`$, $`K(\rho)\le2C`$ for all $`\rho`$.

Now let $`2<p<2q_0+\varepsilon_n`$ (for $`p=2`$ Theorem 2 is trivial). Choose $`p_0`$ with $`\max(p,2q_0)<p_0<2q_0+\varepsilon_n`$. We have shown that $`\sup_\rho K_{n,p_0,2L,2A_0}(\rho)<\infty`$, if $`\Lambda`$ is the constant belonging to $`n,p_0,2L,2A_0`$. The proof of [N, Lemma 2.1] uses only this and interpolation between the exponents $`2`$ and $`p_0`$, and it gives the inequality of Theorem 2 for $`p`$. $`\square`$

The rest of the paper is the proof of Theorem 4.1.

## 3. Localised flows

We combine [N, Corollary 4.8] with a localisation to balls of radius $`\sqrt{T_b}`$ and with an "absorption" of the points where one of the functions is small. In this section $`n\ge4`$.

### 3.1 Setting

*Main indices.* Let $`𝖭\subset\{1,\dots,n\}`$ be a set of $`N\in\{1,n-1\}`$ indices and $`V=\mathrm{span}(e_j:j\notin𝖭)`$. Let $`w>0`$, $`(N-1)w<1`$, $`1<q\le q_1:=Nw\le2`$, $`\kappa_0=1-q/q_1`$, $`\Theta_0>0`$, $`G(z)=z(1+z/\Theta_0)^{-\kappa_0}`$ as in [N, (4.2)]. (For $`N=n-1`$ we shall take $`q=q_1`$, so $`G(z)=z`$.)

*Constants.* $`\zeta\in(0,\frac18]`$ is given. $`G_0`$ is the number of [N, Lemma 4.3]. Let $`H_a\ge2n+10`$, $`N_1=H_a+2n`$ and $`H\ge4N_1+4n+4G_0+10`$; $`W_R`$ is defined with this $`H`$, and
```math
w_r(y)=r^n(1+r|y|)^{-H_a}\ \ (\ge W_r(y)).
```
$`L\ge1`$ is a scaling parameter. In Section 3 the constants $`C,c`$ may depend on all these numbers, on $`n,b,w,q`$, and later on $`q',\mu`$; they do not depend on $`\Theta_0`$, $`\alpha`$, $`s`$, the scales and the functions.

*Scales and balls.* Let $`s\le r_b\le r_a\le1`$, $`T_a=r_a^{-2}`$, $`T_b=r_b^{-2}`$. Let $`x_B`$, $`B\in𝐁`$, be finitely many points with $`|x_B-x_{B'}|\ge\sqrt{T_b}`$ for $`B\ne B'`$; $`B`$ also denotes the ball $`\{|x-x_B|<\sqrt{T_b}\}`$. Put
```math
h_B(x)=(1+r_b^2|x-x_B|^2)^{-N_1}.
```
Then
```math
h_B(x)\le2^{N_1}(1+r_b|x-x'|)^{2N_1}h_B(x'),\qquad|\partial^\gamma h_B|\le C_\gamma r_b^{|\gamma|}h_B,\qquad\sum_Bh_B\le C.\qquad(3.1)
```

*Functions.* For $`m\in𝖭`$ let $`u_m\ge0`$, $`u_m\not\equiv0`$, be a bounded, integrable, smooth function with bounded derivatives such that with smooth functions $`H_\ell,J`$ (depending on $`m`$) which have bounded derivatives and a constant $`C_0`$ depending on $`n`$ only
```math
\partial_mu_m=\mu\sum_{\ell=1}^n\partial_\ell H_\ell+r_bJ,\qquad|H_\ell|\le C_0u_m,\quad|J|\le C_0u_m .\qquad(3.2)
```
For example, let $`G`$ be a wave of index $`m`$ and $`u_m=|U(G;\mu)|^2`$; then (3.2) is [N, Lemma 3.4], because $`s^2\le s\le r_b`$. Let $`\lambda_m>0`$ be numbers with
```math
w_{r_b}*u_m(x_B)\le\lambda_m\qquad(B\in𝐁,\ m\in𝖭).\qquad(3.3)
```

*Coordinates.* Let $`x=𝖫y`$ with $`x_m=Ly_m`$ $`(m\in𝖭)`$, $`x_j=y_j`$ $`(j\notin𝖭)`$, and let $`𝗄_t(x)=L^{-N}p_t(𝖫^{-1}x)`$ be the kernel of $`e^{t\Delta_y}`$ in the coordinates $`x`$. As $`L^{-1}|x|\le|𝖫^{-1}x|\le|x|`$, we have $`𝗄_t\ge L^{-N}p_t`$, and $`𝗄_t(x)\le Ct^{-n/2}e^{-c|x|^2/t}`$. We use Section 4 of [N] in the space of the $`y`$ for the functions $`\lambda_m^{-1}(u_mh_B)\circ𝖫`$, $`m\in𝖭`$ (the indices in $`𝖭`$ play the role of $`1,\dots,N`$), but we write everything in the coordinates $`x`$:
```math
f_{m,B}(t,x)=\lambda_m^{-1}\,𝗄_t*(u_mh_B)(x),\qquad\Phi_B=G\Big(\prod_{m\in𝖭}f_{m,B}^w\Big),\qquad D_B=\Big(t\sum_{m\in𝖭}|𝖫\nabla\log f_{m,B}|^2\Big)^{1/2},\qquadℰ_B(t_1)=\int_{t_1}^\infty\!\!\int\Phi_BD_B^2\,dx\frac{dt}t .
```
Convolution with $`M_t`$ in the variable $`y`$ is, in the variable $`x`$, the convolution with $`M^{𝖫}_R`$, $`R=t^{-1/2}`$, where $`\widehat{M^{𝖫}}(\zeta)=\hat M(𝖫\zeta)`$ and $`M_R(x)=R^nM(Rx)`$.

*Two consequences of (4.8) of [N].* Let $`(t,x)`$ be a point with $`t\le T_b`$ at which (4.8) of [N] holds for the functions $`f_{m,B}`$, let $`R=t^{-1/2}`$, $`j\in𝖭`$. If $`0\le k(z)\le R^n(1+R|z|)^{-n-2G_0-1}`$, then by [N, (3.1)] (with this exponent instead of $`H`$; the proof of [N, (3.1)] needs only an exponent $`>n`$ [editor, A 7]) and $`𝗄_t\ge L^{-N}p_t`$
```math
k*(u_jh_B)(x)\le C\sum_{i\ge0}2^{-(2G_0+1)i}\lambda_jf_{j,B}(4^it,x)\le C\lambda_jf_{j,B}(t,x).\qquad(3.4)
```
Since $`h_B(x)\le C(1+R|z|)^{2N_1}h_B(x-z)`$ for $`R\ge r_b`$, and $`H-2N_1\ge n+2G_0+1`$, this gives
```math
h_B(x)\,W_R*u_j(x)\le C\lambda_jf_{j,B}(t,x).\qquad(3.5)
```

### 3.2 The localised flow

**Proposition 3.1.** There are $`\mu_1,\bar c\in(0,1)`$ and a finite list $`ℒ`$ of Schwartz functions $`M`$ with $`\hat M\in C_c^\infty(\{\xi_V\ne0\})`$, depending on $`n,N,w,q,\zeta`$ only ($`\mu_1`$ also on $`L`$, and $`\bar c`$ also on $`L,H_a,H`$) [editor, A 2, C 7], such that the following holds for $`\mu\le\mu_1`$ and $`0<c_\zeta\le\bar c`$ with a constant $`C`$ depending also on $`c_\zeta`$. Let $`B\in𝐁`$, $`t_b=c_\zeta T_b`$, $`k_1\in𝐍`$ and $`t_a:=4^{k_1}T_a\le t_b`$. Let $`j=j(t,x)\in𝖭`$ be a measurable function and $`𝒴\subset(0,\infty)\times𝐑^n`$ a measurable set. Then
```math
\int\Phi_B(t_a)\,dx\le C\Big(\chi_B|B|+\iint_{𝒴,\,T_a\le t\le t_b}\Phi_BD_B^2\,dx\frac{dt}t+\mathsf{Ev}_B\Big)+(4\zeta)^{k_1+1}ℰ_B(0),\qquad\chi_B=\sum_{m\in𝖭}\big(\lambda_m^{-1}\,w_{r_b}*u_m(x_B)\big)^{q_1}\le N,
```
```math
\mathsf{Ev}_B=\sum_{M\inℒ}\iint_{ℬ_B^*\setminus𝒴,\,T_a\le t\le t_b}\Phi_B\,\frac{h_B^2\,|M^{𝖫}_R*u_j|^2}{(\lambda_jf_{j,B})^2}\,dx\frac{dt}t\qquad(R=t^{-1/2}),
```
where $`ℬ_B^*`$ is a set of points at which (4.8) of [N] holds for the functions $`f_{m,B}`$.

*Proof.* (a) *Structure.* By (3.2) and (3.1)
```math
\partial_m(u_mh_B)=\mu\sum_\ell\partial_\ell(H_\ell h_B)-\mu\sum_\ell H_\ell\partial_\ell h_B+r_bJh_B+u_m\partial_mh_B=\mu\sum_\ell\partial_\ell(H_\ell h_B)+r_bJ',\qquad|J'|\le Cu_mh_B .
```
In the coordinates $`y`$ the derivative $`\partial_{y_m}`$ is $`L\partial_m`$, and $`\partial_\ell`$ is $`\partial_{y_\ell}`$ or $`L^{-1}\partial_{y_\ell}`$. So the functions $`\lambda_m^{-1}(u_mh_B)\circ𝖫`$ satisfy (4.1) of [N] with $`L\mu`$ in the place of $`\mu`$, with the constant $`C_0`$ and with $`w_0=C_Lr_b`$. They are smooth, bounded and integrable with bounded derivatives. Let $`ℒ,C_\zeta,H_1`$ be as in [N, Corollary 4.8] for this $`C_0`$ and the given $`\zeta`$. We take $`\mu_1=\mu_0/L`$ and $`\bar c`$ with $`C_L^2H_1\bar c\le1`$; then $`w_0^2H_1t_b\le1`$.

(b) For $`T_a\le t'\le t_b`$ let $`𝒮(t')=\sup_{t'\le t\le t_b}\int\Phi_B(t)dx+ℰ_B(t')`$. It is finite by [N, (4.4)]. Apply Corollary 4.8 with $`t_1=t`$, $`t_2=t_b`$ for all $`t\in[t',t_b]`$. As $`ℰ_B`$ is decreasing,
```math
𝒮(t')\le C\Big(\int\Phi_B(t_b)dx+ℰ_B(t_b)+\iint_{𝒴,\,t'\le t\le t_b}\Phi_BD_B^2\Big)+2\zetaℰ_B(t'/4)+C_3'\sum_{M\inℒ}\iint_{ℬ^*_B\setminus𝒴,\,t'\le t\le t_b}\Phi_B\frac{|M^{𝖫}_R*(u_jh_B)|^2}{(\lambda_jf_{j,B})^2}dx\frac{dt}t.
```

(c) *Commutator.* By (3.1) $`|h_B(x-z)-h_B(x)|\le Cr_b|z|(1+r_b|z|)^{2N_1}h_B(x-z)`$. As $`r_b\le R`$ and $`M^{𝖫}`$ is a Schwartz function, $`|M^{𝖫}_R*(u_jh_B)-h_B\,M^{𝖫}_R*u_j|\le C\frac{r_b}R\,k*(u_jh_B)`$ with a kernel $`k`$ as in (3.4). So on $`ℬ_B^*`$
```math
\frac{|M^{𝖫}_R*(u_jh_B)|^2}{(\lambda_jf_{j,B})^2}\le2\,\frac{h_B^2|M^{𝖫}_R*u_j|^2}{(\lambda_jf_{j,B})^2}+C_2'\frac t{T_b},\qquad\iint_{t'\le t\le t_b}\Phi_B\frac t{T_b}dx\frac{dt}t\le\frac{t_b}{T_b}\sup_{t'\le t\le t_b}\int\Phi_B(t)dx\le c_\zeta𝒮(t').
```
$`C_2',C_3'`$ do not depend on $`c_\zeta`$ [editor, B 8]. If $`\bar c`$ is small enough, the contribution of the second term is at most $`\frac12𝒮(t')`$, and we subtract it. So
```math
𝒮(t')\le C\Big(\int\Phi_B(t_b)dx+ℰ_B(t_b)+\iint_{𝒴,T_a\le t\le t_b}\Phi_BD_B^2+\mathsf{Ev}_B\Big)+4\zetaℰ_B(t'/4)\qquad(T_a\le t'\le t_b).
```

(d) *Iteration.* Use this for $`t'=t_a,\frac14t_a,\dots,4^{-k_1}t_a=T_a`$, with $`ℰ_B(t'/4)\le𝒮(t'/4)`$ for $`t'>T_a`$ and $`ℰ_B(T_a/4)\leℰ_B(0)`$ in the last step. As $`4\zeta\le\frac12`$, we get the assertion with $`\int\Phi_B(t_b)dx+ℰ_B(t_b)`$ in the place of $`\chi_B|B|`$.

(e) *End.* By [N, (4.4)] $`\int\Phi_B(t_b)dx+ℰ_B(t_b)\le C\int(\sum_mf_{m,B}(t_b))^{q_1}dx`$. We have $`𝗄_{t_b}(z)\le C(1+r_b|z|)^{-2N_1}w_{r_b}(z)`$ with $`C`$ depending on $`c_\zeta`$, so by (3.1), (3.3)
```math
f_{m,B}(t_b,x)\le C\lambda_m^{-1}h_B(x)\,w_{r_b}*u_m(x)\le C\lambda_m^{-1}h_B(x)(1+r_b|x-x_B|)^{H_a}\,w_{r_b}*u_m(x_B)\le C\lambda_m^{-1}\,w_{r_b}*u_m(x_B)\,(1+r_b|x-x_B|)^{-H_a}.\qquad(3.6)
```
Hence the integral is at most $`C\chi_B|B|`$. $`\square`$

### 3.3 Absorption

**Lemma 3.2.** Let $`N=n-1\ge2`$, $`w=\frac{1-\varepsilon_w}{n-2}`$, $`G(z)=z`$, where $`0<\varepsilon_w\le\varepsilon_w(n):=\frac1{2(n-1)}`$ [editor, A 3]. Let $`\varepsilon_a=\frac12\varepsilon_w`$, $`\varepsilon_b=\frac{(n-1)\varepsilon_w}{2-\varepsilon_w}`$, $`\varepsilon_6>0`$, $`\alpha>1`$ and
```math
\Phi_B^{(j)}=\Big(\prod_{m\in𝖭}f_{m,B}^{\varepsilon_b/(n-1)}\cdot f_{j,B}^{1-\varepsilon_b}\Big)^{1-\varepsilon_a}\quad(j\in𝖭),\qquad𝒴_B=\Big\{\Phi_B\le\alpha^{-\varepsilon_6}\sum_{j\in𝖭}\Phi_B^{(j)}\Big\}.
```

(a) $`\displaystyle\iint_{𝒴_B,\,t\le t_b}\Phi_BD_B^2\,dx\frac{dt}t\le C\alpha^{-\varepsilon_6}|B|`$, with $`C`$ depending also on $`\varepsilon_w`$.

(b) If $`(t,x)\notin𝒴_B`$, then $`f_{m,B}(t,x)\ge\alpha^{-2n\varepsilon_6}`$ for all $`m\in𝖭`$.

*Proof.* (a) $`\Phi^{(j)}_B=\prod_mf_{m,B}^{𝗉_m}`$ with $`\sum_m𝗉_m=1-\varepsilon_a`$ and $`𝗉_m\ge c>0`$. With $`X_m=𝖫\nabla\log f_{m,B}`$ and the Cauchy-Schwarz inequality
```math
(\partial_t-\Delta_y)\Phi_B^{(j)}=\Phi_B^{(j)}\Big[\sum_m𝗉_m|X_m|^2-\Big|\sum_m𝗉_mX_m\Big|^2\Big]\ge\varepsilon_a\Phi_B^{(j)}\sum_m𝗉_m|X_m|^2\ge c\,\Phi_B^{(j)}D_B^2/t .
```
For fixed $`t`$ we have $`\Phi_B^{(j)}(t,x)\le C(\sum_mf_{m,B})^{1-\varepsilon_a}\le C_{t,u}h_B(x)^{1/2}`$, which is integrable. So (with a cutoff $`\chi(x/\varrho)`$, $`\varrho\to\infty`$) $`\iint_{t\le t_b}\Phi^{(j)}_BD_B^2dx\frac{dt}t\le C\int\Phi_B^{(j)}(t_b)dx\le C|B|`$ by (3.6), since $`H_a(1-\varepsilon_a)>n`$. (b) Let $`f_{m,B}=\alpha^{-\kappa_m}`$, let $`j`$ be an index for which $`\kappa_j`$ is minimal, $`\sigma=\sum\kappa_m`$, $`\kappa_{max}=\max\kappa_m`$. $`\Phi_B>\alpha^{-\varepsilon_6}\Phi_B^{(j)}`$ means
```math
w\sigma<\varepsilon_6+(1-\varepsilon_a)\Big(\frac{\varepsilon_b}{n-1}\sigma+(1-\varepsilon_b)\kappa_j\Big),\quad\text{i.e.}\quad w'\sigma<\varepsilon_6+(1-\varepsilon_a)(1-\varepsilon_b)\kappa_j,\qquad w'=w-(1-\varepsilon_a)\frac{\varepsilon_b}{n-1}=w-\frac{\varepsilon_w}2 .
```
For small $`\varepsilon_w`$, $`w'\ge\frac1{2n}`$. As $`\sigma\ge\kappa_{max}+(n-2)\kappa_j`$, we get $`w'\kappa_{max}<\varepsilon_6+\big[(1-\varepsilon_a)(1-\varepsilon_b)-(n-2)w'\big]\kappa_j`$, and
```math
(1-\varepsilon_a)(1-\varepsilon_b)-(n-2)w'=1-\frac{\varepsilon_w}2-\frac{(n-1)\varepsilon_w}2-(1-\varepsilon_w)+\frac{(n-2)\varepsilon_w}2=0 .
```
So $`\kappa_{max}<\varepsilon_6/w'\le2n\varepsilon_6`$. $`\square`$

(No upper bound for the functions is needed: the product of the $`n-1`$ functions with the exponents $`\frac1{n-2}`$ has one factor too many, so if one of them is small, the product is much smaller than the largest one.)

Section 6 of `AUDIT-BEYOND-THE-ENERGY-EXPONENT-A.md` derives the absorption of the points of $`𝒴_B`$ a second time, as one pointwise inequality [editor].

### 3.4 The flow inequality

*Data.* Let $`0<\eta\le\frac1{10}`$ and $`\alpha\ge\alpha_0`$, where $`\alpha_0`$ depends on all constants. Let $`𝒰'\subset𝒰\subset𝐑^n`$ be bounded measurable sets with $`|𝒰'|>0`$, and $`E>0`$ a number, with
```math
|𝒰|\le\alpha^\eta|𝒰'|,\qquad E\le\alpha^{6}|𝒰'|.\qquad(3.7)
```
Let $`x_B`$, $`B\in𝐁`$, be a maximal $`\sqrt{T_b}`$-separated subset of $`𝒰'`$. So the balls $`B`$ cover $`𝒰'`$. Let $`𝖼^a,𝖼^b,x_m^a,x_m^b`$ $`(m\in𝖭)`$ be real numbers with $`-1\le𝖼^a,𝖼^b,x_m^b\le10`$, $`-1\le x_m^a\le3`$, such that for all $`x\in𝒰'`$
```math
|𝒰\cap\{|\cdot-x|<\sqrt{T_a}\}|\le C\alpha^{-𝖼^a}|\{|\cdot|<\sqrt{T_a}\}|,\qquad|𝒰\cap\{|\cdot-x|<\sqrt{T_b}\}|\ge c\,\alpha^{-𝖼^b}|\{|\cdot|<\sqrt{T_b}\}|,\qquad(3.8)
```
and for all $`m\in𝖭`$
```math
w_{r_a}*u_m(x)\ge c\,\alpha^{2-x_m^a},\qquadℳu_m(x)\le\alpha^3,\qquad w_{r_b}*u_m(x)\le C\alpha^{2-x_m^b}=:\lambda_m\qquad(x\in𝒰');\qquad\int u_m^qdx\le\alpha^{20n}E .\qquad(3.9)
```
We consider two cases.

* *Case 1:* $`N=n-1`$, $`w=\frac{1-\varepsilon_w}{n-2}`$ with a number $`\varepsilon_w\in[\eta,\varepsilon_w(n)]`$, $`q=q_1`$ (so $`G(z)=z`$), and $`𝒴=𝒴_B`$ is the set of Lemma 3.2 with $`\varepsilon_6=\eta`$.
* *Case 2:* $`N=1`$, $`𝖭=\{m\}`$, $`w=q_1=2`$, $`1<q<2`$, $`\Theta_0=\alpha^{2(x_m^b-x_m^a)}`$, $`𝒴=\emptyset`$. In this case we assume $`E\le\alpha^{2q+\eta}|𝒰'|`$ and $`\int u_m^q\le CE`$, but we do not need the second inequality in (3.8), and there is no number $`𝖼^b`$.

**Proposition 3.3.** There are $`C_5=C_5(n)`$, a choice of $`H_a,\zeta`$ depending on $`n,q,\eta`$ only, and $`\alpha_0`$, depending on all parameters (also on $`\varepsilon_w`$ in Case 1), such that in both cases the following holds for $`\alpha\ge\alpha_0`$ if $`\mu\le\mu_1`$ and $`T_b\ge\alpha^{2\eta}T_a`$. Let $`j=j(t,x,B)\in𝖭`$ be measurable. If
```math
\sum_{B\in𝐁}\mathsf{Ev}_B\le\alpha^{-C_5\eta}\,\alpha^{w\sum_{m\in𝖭}(x_m^b-x_m^a)+𝖼^a}\,|𝒰'|,\qquad(3.10)
```
then
```math
𝖼^b-𝖼^a\ge w\sum_{m\in𝖭}(x_m^b-x_m^a)-C_5\eta\ \ \text{(Case 1)},\qquad q\,x_m^b-𝖼^a\ge2(x_m^b-x_m^a)-C_5\eta\ \ \text{(Case 2)}.\qquad(3.11)
```

*Proof.* Let $`H_a\ge2n+10`$ be so large that $`(H_a-n)\eta\ge20`$. Fix $`c_\zeta\in(0,\bar c]`$. It may be chosen smaller later (Lemma 5.2, Lemma 6.5, Proposition 7.3). The constants $`C`$ and $`\alpha_0`$ depend on it; $`H_a,\zeta`$ and $`C_5`$ do not [editor, A 1]. Let $`k_1`$ be minimal with $`4^{k_1}\ge\alpha^\eta`$; so $`t_a=4^{k_1}T_a\le4\alpha^\eta T_a\le c_\zeta T_b=t_b`$ for $`\alpha\ge\alpha_0`$.

*Lower bound at the time $`t_a`$.* Let $`x\in𝒰'\cap B`$. By [N, (3.1)] $`c\,\alpha^{2-x_m^a}\le w_{r_a}*u_m(x)\le C\sum_k2^{-(H_a-n)k}P_{4^kT_a}u_m(x)`$. The terms with $`k\ge k_1`$ have a sum $`\le C2^{-(H_a-n)k_1}ℳu_m(x)\le C\alpha^{-10+3}`$, which is less than half of the left side. For $`k<k_1`$, $`P_{4^kT_a}u_m\le2^{n(k_1-1-k)}P_{t_a/4}u_m`$ by (H1). So $`P_{t_a/4}u_m(x)\ge c2^{-nk_1}\alpha^{2-x_m^a}\ge c\,\alpha^{-n\eta}\alpha^{2-x_m^a}`$. Let $`|x'-x|<\sqrt{T_a}`$. By (3.1), $`h_B(x'-z)\ge c(1+|z|/\sqrt{t_a})^{-2N_1}h_B(x')`$ and $`h_B(x')\ge c`$; as $`p_{t_a}(z)(1+|z|/\sqrt{t_a})^{-2N_1}\ge cp_{t_a/2}(z)`$, we get with (H2)
```math
f_{m,B}(t_a,x')\ge c\lambda_m^{-1}P_{t_a}(u_mh_B)(x')\ge c\lambda_m^{-1}P_{t_a/2}u_m(x')\ge c\lambda_m^{-1}P_{t_a/4}u_m(x)\ge c\,\alpha^{-n\eta}\alpha^{x_m^b-x_m^a}.
```
So $`\Phi_B(t_a,\cdot)\ge\alpha^{-C\eta}\alpha^{w\sum(x_m^b-x_m^a)}`$ on $`\{|x'-x|<\sqrt{T_a}\}`$; in Case 2 because $`f_{m,B}^2\ge c\,\alpha^{-2n\eta}\Theta_0`$, $`G`$ is increasing and $`G(z)\ge\frac12z`$ for $`z\le\Theta_0`$. Take a maximal $`\sqrt{T_a}`$-separated subset $`\{x_i\}`$ of $`𝒰'\cap B`$. The balls $`\{|x'-x_i|<\frac12\sqrt{T_a}\}`$ are disjoint, and by (3.8) the sum of their measures is $`\ge c\,\alpha^{𝖼^a}|𝒰'\cap B|`$. Hence
```math
\sum_B\int\Phi_B(t_a)dx\ge\alpha^{-C\eta}\,\alpha^{w\sum_m(x_m^b-x_m^a)+𝖼^a}|𝒰'|=:𝖠.
```

*Upper bound.* We sum Proposition 3.1 over $`B`$. In Case 1, by (3.8) and the bounded overlap of the balls, $`\sum_B|B|\le C\alpha^{𝖼^b}\sum_B|𝒰\cap B|\le C\alpha^{𝖼^b}|𝒰|\le C\alpha^{𝖼^b+\eta}|𝒰'|=:𝖤`$. In Case 2 we use that $`w_{r_b}*u_m(x_B)\le\min(\lambda_m,C\,w_{r_b}*u_m(y))`$ for $`y\in B`$, so
```math
\sum_B\chi_B|B|\le\lambda_m^{-q}\sum_B\big(w_{r_b}*u_m(x_B)\big)^q|B|\le C\lambda_m^{-q}\int(w_{r_b}*u_m)^q\le C\lambda_m^{-q}E\le C\alpha^{q\,x_m^b+\eta}|𝒰'|=:𝖤 .
```
The integral over $`𝒴_B`$ is $`\le C|B|`$ by Lemma 3.2(a). By [N, (4.4)], $`ℰ_B(0)\le C\Theta_0^{\kappa_0}\int(\sum_m\lambda_m^{-1}u_mh_B)^qdx`$ (the factor $`\Theta_0^{\kappa_0}`$ is absent in Case 1), so by (3.1), (3.9), (3.7) $`\sum_Bℰ_B(0)\le\alpha^{C_9}|𝒰'|`$ with $`C_9=C_9(n)`$ [editor, B 8]. As $`4^{k_1}\ge\alpha^\eta`$, $`(4\zeta)^{k_1}\le\alpha^{-\eta\log_4(1/4\zeta)}`$. We choose $`\zeta`$, depending on $`\eta,n`$, such that this is $`\le\alpha^{-C_9-40n}`$. Since $`𝖠\ge\alpha^{-30n}|𝒰'|`$, the last term in Proposition 3.1 is negligible:
```math
𝖠\le C𝖤+C\sum_B\mathsf{Ev}_B .
```
If (3.10) holds with a large $`C_5`$, the last sum is at most $`\frac12𝖠`$, and (3.11) follows. $`\square`$

### 3.5 The cost of the events

*Pieces.* By a finite smooth partition we write each $`M^{𝖫}`$, $`M\inℒ`$, as a sum of functions $`M_\iota`$ with $`\hat M_\iota\in C_c^\infty(𝒟_\iota)`$, $`𝒟_\iota`$ a small closed ball. So $`|M^{𝖫}_R*u|^2\le C\sum_\iota|(M_\iota)_R*u|^2`$. In the support of $`\widehat{M^{𝖫}}`$ we have $`c_{ℒ}\le|\zeta_V|\le C_{ℒ}`$ and $`|\zeta_m|\le C_{ℒ}/L`$ for $`m\in𝖭`$. So by the choice of $`L`$ we may assume that
```math
c_{ℒ}\le|D_V|\le C_{ℒ},\qquad\big|D/|D_V|-D^\iota\big|\le\tfrac12\varrho_0\qquad(D\in𝒟_\iota)\qquad(3.12)
```
with a unit vector $`D^\iota\in V`$, where $`\varrho_0>0`$ is a given small number; $`L`$ depends on $`\varrho_0`$ and $`ℒ`$.

**Lemma 3.4.** Let $`1<q'<2`$. For measurable $`j=j(t,x,B)`$, and for each choice of $`\gamma_j\in\{q',2\}`$, $`j\in𝖭`$, we have
```math
\sum_B\mathsf{Ev}_B\le C\sum_{j\in𝖭}\Pi_j\sum_\iota\int_1^2\sum_{R\inℛ_\varrho,\,t_b^{-1/2}\le R\le r_a}\int(W_R*u_j)^{\gamma_j-2}\,|(M_\iota)_R*u_j|^2\,dx\,\frac{d\varrho}\varrho,
```
where $`\Pi_j`$ is the supremum of $`\Phi_B(\lambda_jf_{j,B})^{-\gamma_j}`$ over all $`B`$ and all $`(t,x)\inℬ_B^*\setminus𝒴`$ with $`T_a\le t\le t_b`$, $`j(t,x,B)=j`$, and $`ℛ_\varrho=\{\varrho2^\nu:\nu\in𝐙\}`$.

*Proof.* For $`\gamma_j=q'<2`$, (3.5) gives $`(\lambda_jf_{j,B})^{q'-2}h_B^2\le C\,h_B^{q'}(W_R*u_j)^{q'-2}`$ on $`ℬ_B^*`$. For $`\gamma_j=2`$ this is trivial. So the integrand of $`\mathsf{Ev}_B`$ at a point with $`j(t,x,B)=j`$ is at most $`C\Pi_jh_B^{\gamma_j}(W_R*u_j)^{\gamma_j-2}|M_R^{𝖫}*u_j|^2`$. Sum over $`B`$ with (3.1) and use $`\frac{dt}t=2\frac{dR}R`$. $`\square`$

*Remark.* The estimate can be applied separately to classes of events. Let $`𝒞`$ be a set of triples $`(t,x,B)`$ with $`(t,x)\inℬ_B^*\setminus𝒴`$, $`T_a\le t\le t_b`$ and $`j(t,x,B)=j`$. The part of $`\sum_B\mathsf{Ev}_B`$ which belongs to $`𝒞`$ is at most
```math
C\Pi\sum_\iota\int_1^2\sum_{R\inℛ_\varrho,\,t_b^{-1/2}\le R\le r_a}\int\Big(\sum_{B:(t,x,B)\in𝒞}h_B(x)^{\gamma_j}\Big)(W_R*u_j)^{\gamma_j-2}|(M_\iota)_R*u_j|^2dx\frac{d\varrho}\varrho,\qquad t=R^{-2},\qquad(3.13)
```
where $`\Pi`$ is the supremum of $`\Phi_B(\lambda_jf_{j,B})^{-\gamma_j}`$ over $`𝒞`$. By (3.1) the sum over $`B`$ is bounded, and it is 0 if there is no $`B`$ with $`(t,x,B)\in𝒞`$.

---

Next part: [`NOTE-BEYOND-THE-ENERGY-EXPONENT-2.md`](NOTE-BEYOND-THE-ENERGY-EXPONENT-2.md) (Sections 4 and 5).
