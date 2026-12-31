*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS.md` (one file at that time), Sections 4 and 5; the other sections are the subject of the reports `AUDIT-NLS-CIRCLE-1.md`, `AUDIT-NLS-CIRCLE-3.md`, `AUDIT-NLS-CIRCLE-4.md`, `AUDIT-NLS-CIRCLE-5.md`, `AUDIT-NLS-CIRCLE-6.md`. The findings 1 to 9 in Section 3 are carried out in the published version. In this report v1 is the audited version, and v0 is an earlier version of the same day; v0 and the author's list of the 18 small changes from v0 to v1 ("items") are not published. The programs are in `checks/nls-circle-audit-2`. sha256 of the original report: 911d91b6fac69798520aca878a53327107efe054f744064275e535244d59852d.*

# Audit 2 of `NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS.md`: Sections 4 and 5

**Object.** The audited version v1 (209266 bytes, sha256 `f50d5e5fe0cbe084bdd659a85e4d55eff4eced12f33b489ac20935b8ba968c0a`, checked). I started with v0 (an earlier version, sha256 `48f451ed…fdb553`, checked). Line numbers refer to v1. The statements of Sections 2 and 3, mainly Lemma 3.2 and (3.7), are taken as given.

## 1. Verdict

**Sections 4 and 5 as a whole: VALID**, for v1 and for v0.

I read both sections line by line five times and re-derived every statement. I found no mathematical error and no gap. No constant is used before it is chosen. No constant depends on the number of modes, the generation, the box, the angles or $`N`$, apart from the explicit factors $`\#\Lambda`$ in Lemma 4.4(b) and $`\#𝒩`$ in Lemma 4.5. The nine findings in Section 3 are editorial: none of them changes a formula, a constant or a statement.

| Item (line in v1) | Verdict | Finding |
|---|---|---|
| 4.1: systems, series, quasi-norms, (4.2), (4.4) (336–380) | VALID | 4, 5 |
| (4.5), Lemma 4.1 (394, 396) | VALID | |
| Lemma 4.2 (410) | VALID | |
| (4.6), Lemma 4.3(a), (b) (416, 422) | VALID | |
| Lemma 4.4(a), (b) (434) | VALID | 1 |
| Lemma 4.5 with its last statement, (4.7), (4.8) (450–474) | VALID | |
| (4.10), Lemma 4.6(a), (b) (484, 488) | VALID | |
| 5.1: the numbers, (5.1), (5.2) (506–520) | VALID | |
| 5.2: modes and units, (5.3)–(5.5) (522–546) | VALID | 2 |
| 5.3: boxes and systems, (5.6), (5.8) (548–572) | VALID | 2, 7 |
| Lemma 5.1 (574) | VALID | 9 |
| 5.4: mixed systems, Lemma 5.2(a), (b) (580, 589) | VALID | 3, 8 |
| Polar system, Lemma 5.3 (599, 605) | VALID | |
| 5.5: (5.9)–(5.12) (609–633) | VALID | |
| Lemma 5.4 (635) | VALID | |
| Lemma 5.5(a), (b), (c) (641) | VALID | 6 |
| **Sections 4 and 5 as a whole** | **VALID** | |

(5.7) is a hypothesis in Section 5; it is proved in 6.5. The two sections contain no proposition, theorem or corollary.

## 2. From v0 to v1

A program confirms that the 18 replacements in the author's list of changes turn v0 into v1 byte by byte. Only items 9, 10 and 11 lie in Sections 4 and 5. They change no formula, constant or statement.

* **Item 9** (the letter $`A`$ for sets of modes) is correct. The last lines of the proof of Lemma 5.2 also use it, in $`𝔲(A)\ge𝔲^-`$.
* **Item 10** ($`Y_{n+1}^{1/8}\le Y_n^{0.4}`$, line 578) is correct, since $`0.375\,(1.001m_n+1)\le1.2m_n`$. It closes a small omission of v0: the third case of the units needs $`u_n(\langle j\rangle)=2^{-1.2m_n}\langle j\rangle^{-q}`$.
* **Item 11** (in part (c) of Lemma 5.5 replace $`n`$ by $`l`$) is correct.

## 3. Findings

All are cosmetic. The first three concern sentences whose stated reason or hypothesis is incomplete.

1. **Proof of Lemma 4.4(b) (446).** "$`g_0=g(J(v),s,m)\in𝒜`$" does not follow from the hypotheses, because nothing is assumed about the size of $`g`$. Only $`1/g_0\in𝒜`$ and $`g_a/g_0\in𝒜`$ are used, and both are true. The proof also uses without a word that the points of $`D_\sigma`$ lie in $`𝒫_Q(v)`$. This follows from the hypothesis: $`\#\Lambda(e^2/Q)^s\le\frac12`$ gives $`Q\ge2^{10}e^2`$.
   *Suggested text:* "Let $`g_0=g(J(v),s,m)`$; by assumption $`1/g_0\in𝒜`$ and $`\|1/g_0\|\le1/\chi`$. By the assumption on $`Q`$ we have $`e^2<Q`$, so the points of $`D_\sigma`$ belong to $`𝒫_Q(v)`$."

2. **(5.5) and (5.6) (544, 558).** The proof of (5.5) uses $`3Y_n\le2^{4\cdot10^{-8}m_n}`$, which needs $`m_n\ge1.6\cdot10^8`$. The words "in particular for $`j\in𝒜_n`$" in (5.6) need $`m_n\ge100`$. "$`m_0`$ large" is not said at these places. The proof of (5.5) also does not mention the sum of the part with $`a_i`$. (The assertion (5.5) is true for every $`m_0`$: if the sum is not empty, then $`Y_n\ge2`$, so $`m_n\ge q/3`$, and $`2^{-4\cdot10^{-5}m_n}`$ is far smaller than all constants.)
   *Suggested text:* at the beginning of 5.2 "$`m_0`$ is assumed to be large", and in the proof of (5.5) "the part with $`a_i`$ contributes at most $`C\sum_{\langle i\rangle\ge2}\langle i\rangle^{-Ms/2}`$, which is negligible".

3. **Lemma 5.2 (589).** The systems $`𝔖_{n'}(B)`$ and $`𝔖_{n',l}(B)`$ are defined only if (5.7) holds on $`B_{n'}`$. Lemma 5.3 says this, Lemma 5.2 does not.
   *Suggested text:* "Let $`m_0`$ be large, $`0\le n'<l`$, let (5.7) hold on $`B_{n'}`$, and $`B\subset B_{n'}`$."

4. **4.1 (348).** $`D_\sigma`$ is defined for all $`\sigma\ge0`$, but $`(J_j+𝔲_jy_j)^{1/2}`$ is certain to be holomorphic on it only for $`e^\sigma<8`$. Where this matters, only $`\sigma\le1`$ occurs. One could add "($`\sigma\le1`$ in all applications)".

5. **4.1 (378).** Two facts are used without being said: a function determines the coefficients of its series if the quasi-norm is finite, and the quasi-norms are countably subadditive (Neumann series in Lemma 4.4, power series in $`t`$). Both are immediate, see 4(a).

6. **Proof of Lemma 5.5 (649).** The factors $`r^{C(q)}`$ are allowed first of all because of (5.11): every unused letter gives a factor $`A^{1/50}`$, so $`\sum_rr^{C(q)}A^{(r-6)/50}\le C(q)`$. The text quotes only (5.2).
   *Suggested text:* "… are allowed, by (5.11) and (5.2)."

7. **5.3 (560).** The $`\sigma`$-algebra $`𝔉_n`$ is never used; 8.3 conditions on the box $`B_n`$ directly. It can be deleted.

8. **5.4 and 6.4 (582, 795), optional.** In 6.4 the flow of $`F_n`$ is used in $`𝔖_n`$ and in $`𝔖_{n,l}`$. One sentence could say that for $`\sigma\le1`$ the domain $`D_\sigma`$ of $`𝔖_{n',l}`$ is contained in that of $`𝔖_{n'}`$, so that both flows are the same map. (The units do not increase, and $`e^2`$ times the unit of a new mode $`i`$ is less than $`p_{n',i}`$, by (ii) of Lemma 4.5.)

9. **Lemma 5.1 (574), optional.** The product of the factors $`2^{0.28\Delta_n}`$ over all $`n`$ is not bounded. The text does not claim this, but a reader may expect it. One could add: "This loss is compensated in Section 8.3 by the probability of a resonance." See 4(h).

## 4. Answers to nine groups of questions, (a) to (i)

**(a) Section 4.1.** The quasi-norm is defined for formal series. If it is finite, then because of $`s<1`$ the series converges absolutely on $`D_\sigma`$. Its coefficients are Fourier coefficients in $`\theta_j`$ and Taylor coefficients in $`y_j,z_j,\bar z_j`$, where $`z_j`$ and $`\bar z_j`$ are independent variables. So a function determines its coefficients, and equality of functions is the same as equality of coefficients. Each $`\|G^\iota_{𝔪,e}\|`$ is at most $`[\![G]\!]^{1/s}`$ times its weight, and $`𝒜`$ is a Banach algebra; this gives completeness and countable subadditivity. The spectators and $`m`$ are parameters. The derivatives with respect to $`s_i`$ are carried along by $`\varepsilon_1,\varepsilon_2`$, so no part of the domain $`|s_i|<p_i`$ is lost. The derivative with respect to $`m`$ is taken only at the end, by Cauchy's estimate with $`𝔲_*`$. For $`\iota=(i,i)`$ the $`\varepsilon_1\varepsilon_2`$-term is $`\partial_{s_i}^2G`$, as it must be. All lines of (4.2) hold, also for empty $`A`$ or $`A'`$.

**(b) Lemmas 4.1–4.3.** The suprema over $`h`$, $`\iota`$ and the component stand inside the sum over the relative index, and the mode of a displaced letter already belongs to $`\mathrm{supp}\,𝔪`$. So the choice of $`r`$ letters costs only $`\binom{|𝔪|}r`$, and the number of modes does not enter. My constants:

* $`c_s=6.6428`$; $`\sup_rre^{-s\delta r}=3.68/\delta\le4/\delta`$;
* $`c_1=s/(4c_s)=3.76\cdot10^{-3}`$; $`c_2=s/(16c_s)=9.4\cdot10^{-4}`$; $`C=16c_s/s=1063`$ in Lemma 4.3.

All components of $`X_F`$ have the relative index $`\kappa(𝔪)`$, and their support together with $`h`$ is $`\mathrm{supp}\,𝔪`$. This is why no weight is lost. The passage to sup norms is $`\|\cdot\|_{\ell^1}\le\|\cdot\|_{\ell^s}`$: every component of $`w(t)`$ is at most $`\eta^{1/s}\le\eta\le0.0076\,\delta`$. As $`e^{\sigma+\delta}-e^\sigma\ge\delta`$, the flow stays in $`D_{\sigma+\delta}`$. There is no separate estimate for the bracket, and none is needed: $`\{G,F\}`$ is the coefficient of $`t`$ in Lemma 4.3. Its first and second derivatives with respect to the spectators are contained in the components $`e\ne\emptyset`$.

**(c) Lemma 4.4.** (a) follows from the second line of (4.2). In (b), Cauchy's estimate for a mode with $`a_j\ge1`$ and minimal unit gives $`\|g_a\|\le D\,𝔲(\mathrm{supp}\,a)\,Q^{1-|a|}`$, which is exactly the weight. For $`g^\iota-g_0`$ I get the bound $`(2e^{2s}+6)\,\#\Lambda\,D^s`$. The hypotheses are satisfied in Lemma 6.3(b).

**(d) Lemma 4.5.** By (i) each letter costs a factor at most $`1`$, also if its mode changes from far to close: $`\frac1{2e^s}\cdot e^s\cdot2=1`$. So no factor depends on the degree. The change of the units costs $`L^s`$ once for each monomial and not once for each letter, because the weight contains only the smallest unit. In the last coordinate change of (4.8) the binomial series converges, because $`e\,\widetilde{𝔲}_j/\widetilde J_j\le e/8`$. The factor $`1+\#𝒩`$ cannot be dropped in general: for $`G=\sum_{i\in𝒩}s_i/\langle i\rangle`$ and small $`p_i`$ the quotient of the quasi-norms grows like $`\sum_{𝒩}\langle i\rangle^{-s}`$ (17.8 for 60 modes). It is harmless, since $`\#𝒩\le3Y_{n+1}`$. A second derivation is in Section 5.

**(e) Section 4.5.** The gain is real.

* If the mode $`h`$ occurs with two letters, in particular with a cancelling pair, these two letters alone give the factor $`R_h`$, and the conservation laws are not needed.
* If it occurs with one letter, then $`\kappa_h=\pm1`$, and momentum (for $`h=0`$: charge) gives another mode $`j'`$ with $`\kappa_{j'}\ne0`$ and $`\langle j'\rangle\ge\langle h\rangle/r`$. If $`j'`$ is far, the two letters give $`(R_hR_{j'})^{1/2}\le(C_Lr^{C_R})^{1/2}R_h`$. If $`j'`$ is close, (4.9) says $`R_h\ge1/(C_Lr^{C_R})`$, and nothing has to be gained.

So monomials whose two largest letters cancel in the momentum cause no problem. In Lemma 4.6(a) a new mode $`h\in𝒩`$ is treated with $`\partial_{s_h}F`$ and the pairs $`(h,h)`$, $`(i,h)`$; here $`i\ne h`$, because $`i`$ is still a spectator. In (b) I get $`C\approx14.1`$ for each letter and $`c_3\approx10^{-23}`$.

**(f) Numbers.** `check_numbers.py` checks 95 equalities and inequalities between exponents in exact fractions: those of Section 5, and those of Sections 6–8 and 13.3 which use them. `check_sec13_part.py` checks 19 more. All are true. (A number $`g_1`$, about which I was asked, does not occur in the text.) The smallest reserves where it matters:

| Place | Computed | Needed | Reserve |
|---|---|---|---|
| Lemma 5.1, $`2g\,m_{n+1}\le0.21\Delta_n`$ (coefficients of $`m_n`$) | $`2.002\cdot10^{-4}`$ | $`2.1\cdot10^{-4}`$ | $`9.8\cdot10^{-6}`$ |
| Lemma 5.1, total loss (coefficient of $`\Delta_n`$) | 0.271 | 0.28 | $`9\cdot10^{-3}`$ |
| Lemma 5.5(a), $`s`$-th power (coefficient of $`m_0`$) | −0.176979 | −0.1769 | $`7.9\cdot10^{-5}`$ |
| Lemma 5.5(b), $`s`$-th power (coefficient of $`m_n`$) | −0.176682 | −0.1765 | $`1.8\cdot10^{-4}`$ |
| Lemma 5.5(c), $`s`$-th power (coefficient of $`m_l`$) | −0.24 | −0.239 | $`1.0\cdot10^{-3}`$ |
| (6.11) (coefficient of $`m_n`$) | −0.07241 | −0.0724 | $`1.0\cdot10^{-5}`$ |

The factors $`\Upsilon_n=2^{10^{-5}m_n}`$ have to fit into the reserves of Lemma 5.5, and they do. In (6.11) no $`\Upsilon_n`$ is needed, only a constant.

**(g) Sections 5.2, 5.3.** All three sets of modes increase with $`n`$. Close modes stay close, and a mode that becomes close at the generation $`n+1`$ was already dynamic at the generation $`n`$, because $`\langle j\rangle\le2^{1.3m_{n+1}/M}\le Y_n`$. The boxes are dyadic and refine each other. The given point always lies in the domain $`D_0`$ of $`𝔖_n`$: $`y_j=0`$ and $`\theta_j`$ is real for close modes; $`|z_j|^2\le2.1\cdot2^{-gm_n}`$ for far modes; $`s_i\le2.1a_i\le\frac12p_{n,i}`$ for spectators, because $`i\notin\Lambda_n^{\rm c}`$ means $`a_i<2^{-(1.2+g)m_n}\langle i\rangle^{-q}`$; and $`m=𝗆(v)`$. (5.7) is a hypothesis in Section 5. It is trivial for $`n=0`$ and follows from (6.1) in the induction, without a circle: the proof of (6.1) in 6.5 uses only the quasi-norm of $`F_n`$ in $`𝔖_n`$ and (5.7) for $`n`$.

**(h) Lemmas 5.1–5.3.** *The loss of Lemma 5.1 is not finite in total:* the product of the factors is $`2^{0.28(m_n-m_0)}`$. It need not be finite. In 8.3 the factor $`2^{0.28\Delta_n}`$ is multiplied by the probability $`2^{-0.87\Delta_n}`$ of a resonance, and $`2^{-0.59\Delta_n}`$ remains. The terms $`V^{(l)}`$ pass through many generations, but for them Lemma 5.2(b) has no loss at all, and Lemma 5.2(a) is applied only to $`F_n`$.

* In Lemma 5.2(a), (4.9) holds with $`C_L=1`$, $`C_R=8q`$. The largest slope of $`\psi_l\phi`$ that really occurs is $`4.6q`$ (for $`m_{n'}=m_l/4`$ at $`w=Y_l^{1/4}`$); the text proves $`7.4q`$ and needs $`8q`$. A close partner $`j'`$ forces $`r^{8q}\ge2^{2.4m_l}`$.
* In Lemma 5.3, (4.9) holds with $`C_L=2^{2gm_n}`$, $`C_R=M`$, and $`J_j/𝔲^{\rm a}_{n,j}`$ lies in $`[10,105]\subset[8,200]`$.
* The powers $`(C/\delta_n)^C`$ with $`C=C(q)`$ or $`C(M)`$ are at most $`\Upsilon_n`$ by (5.2), because $`C_1`$ in (5.2) may depend on $`M`$ and is fixed before $`m_0`$.

**(i) Section 5.5.** (5.9) and (5.10) are correct; the number of orderings of $`\lambda`$ is $`r(r-1)/t^2`$ times that of $`\lambda'`$, as stated. In Lemma 5.4 at least two letters remain for second derivatives, which gives $`A^{1/2}`$, and at least none for third derivatives, which gives $`C(f)\langle h\rangle^2/d_{ij}`$. The pieces $`V^{(l)}`$ exhaust the terms with $`k\ne0`$ and $`\mathrm{supp}\,k\not\subset\Lambda_0`$. In Lemma 5.5 the decay of the data enters in two ways only: a mode that is not active satisfies $`a_j<2^{-0.99m_{n-1}}`$, and a close mode satisfies $`\langle j\rangle^q\le2^{2\cdot10^{-7}m_n}`$ by (5.3), because $`M/q\ge10^7`$. In (c) the bound $`W^{-4q}`$ from (3.7) is needed only when the fourth letter is lower than $`Y_l^{0.4}`$; above this height the four amplitudes suffice. Lemma 5.5 is derived a second time in Section 6.

**General points.** The order of the choices is $`s,q,g,\mu`$; then $`f`$ and $`M`$; then the constants $`C(f),C_0(f),C(q),C(M)`$; then $`m_0\ge m_*(f,M)`$, that is, $`A`$. Apart from the places in finding 2 every smallness assumption is stated.

## 5. Second derivation of Lemma 4.5

The proof is organised differently from the text: first all old letters at once, then the new modes one at a time. It gives slightly more than the lemma, namely

```math
[\![G]\!]^\sim_{\widetilde\sigma}\le\Bigl(\tfrac43L^s+\tfrac43e^{2s}\,\#𝒩\Bigr)[\![G]\!]_\sigma,\qquad\tfrac43e^{2s}<1.63 ,
```

and the part with $`e\ne\emptyset`$ has only the factor $`\frac43`$.

*Notation.* For a system, an index $`\kappa`$, $`e\subset\{1,2\}`$ and $`\iota`$ let

```math
N^e_\iota(\kappa)=\sum_{\kappa(𝔪)=\kappa}\Bigl(\frac{\|G^\iota_{𝔪,e}\|}{\omega_\iota(\mathrm{supp}\,𝔪,e)}\Bigr)^se^{s\sigma|𝔪|},\qquad\text{so}\quad[\![G]\!]_\sigma=\sum_\kappa\sup_\iota\sum_eN^e_\iota(\kappa) .
```

$`N^\emptyset`$ does not depend on $`\iota`$.

*Step B: the old letters.* For the modes in $`\Lambda`$ take the letters, units and centres of $`\widetilde{𝔖}`$, and take also $`\widetilde B,\widetilde{𝔲}^\pm,\widetilde{𝔲}_*,\widetilde\sigma`$ and the numbers $`\widetilde p_i`$ for $`i\in\widetilde S`$. The modes of $`𝒩`$ remain spectators with the old $`p_i`$. In every monomial $`𝔪`$ replace each letter by its series from (i). Since $`|\sum c|^s\le\sum|c|^s`$ and the degree is subadditive, the coefficients $`c`$ of the monomials $`𝔪'`$ which arise from $`𝔪`$ satisfy $`\sum\|c\|^se^{s\widetilde\sigma|𝔪'|}\le e^{s\sigma|𝔪|}`$. The index does not change, and $`\mathrm{supp}\,𝔪'\subset A:=\mathrm{supp}\,𝔪`$. If $`\mathrm{supp}\,𝔪'\ne\emptyset`$, then $`\widetilde{𝔲}(\mathrm{supp}\,𝔪')\ge\min_{j\in A}\widetilde{𝔲}_j\ge𝔲(A)/L`$. If $`\mathrm{supp}\,𝔪'=\emptyset`$, then $`\widetilde{𝔲}^+\ge𝔲^+/L\ge𝔲(A)/L`$. For $`e\ne\emptyset`$ the weight does not depend on the support, and it does not decrease, because $`\widetilde{𝔲}^-\le𝔲^-`$. Hence for every $`\kappa`$

```math
N^\emptyset\ \text{becomes at most}\ L^sN^\emptyset,\qquad N^e_\iota\ \text{becomes at most}\ N^e_\iota\quad(e\ne\emptyset).
```

*Step A: one mode $`i\in𝒩`$ becomes dynamic.* Let $`𝔲=\widetilde{𝔲}_i`$, $`J=\sup\widetilde J_i`$ ($`J=0`$ if $`i`$ is far), $`p=p_i`$, and $`\beta=b_i^s=2\bigl(e^2(J+𝔲)/p\bigr)^s\le\frac14`$. Let $`g`$ be a coefficient, or a derivative of a coefficient with respect to other spectators.

* *$`i`$ far:* $`s_i=𝔲z_i\bar z_i`$. The coefficient $`\gamma_c`$ of $`(z_i\bar z_i)^c`$ satisfies $`\|\gamma_c\|\le\|g\|(𝔲/p)^c`$, and $`\|\gamma_c\|\le\frac{𝔲}c\|\partial_{s_i}g\|(𝔲/p)^{c-1}`$ for $`c\ge1`$. The degree is $`2c`$. Let $`\tau=(e^{2\widetilde\sigma}𝔲/p)^s`$.
* *$`i`$ close:* $`s_i=\widetilde J_i+𝔲y_i`$. The coefficient of $`y_i^c`$ is $`\gamma_c=𝔲^c\,\partial_{s_i}^cg(\widetilde J_i)/c!`$. Cauchy's estimate in the disc $`|s_i-\widetilde J_i|<p-J`$ gives the same two bounds with $`p-J`$ in place of $`p`$. The degree is $`c`$. Let $`\tau=(e^{\widetilde\sigma}𝔲/(p-J))^s`$.

In both cases $`\tau\le\beta/2`$ (in the second case because $`J/p\le e^{-2}8^{-10}`$). Therefore

```math
\sum_{c\ge0}\|\gamma_c\|^se^{s\widetilde\sigma\deg}\le\frac{\|g\|^s}{1-\tau},\qquad\sum_{c\ge1}\Bigl(\frac{\|\gamma_c\|}{𝔲}\Bigr)^se^{s\widetilde\sigma\deg}\le\frac{e^{2s}\,\|\partial_{s_i}g\|^s}{1-\tau} .
```

For $`e=\emptyset`$ and $`c\ge1`$ the new weight is the minimum of the old one and $`𝔲`$, and $`\min(a,b)^{-s}\le a^{-s}+b^{-s}`$. For $`c=0`$ the weight is the old one. Moreover $`\|\partial_{s_i}G_{𝔪}\|\le\langle i\rangle\|\partial_{s_i}G_{𝔪}\|`$. With $`P_i=1/(1-b_i^s)`$ we get for every $`\kappa`$

```math
N^\emptyset_{\rm new}\le P_iN^\emptyset+e^{2s}P_iN^{\{1\}}_{(i,i)},\qquad N^e_{\iota,{\rm new}}\le P_iN^e_\iota\quad(e\ne\emptyset,\ \iota\ \text{a pair of the remaining spectators}).
```

*Conclusion.* The quantities with $`e\ne\emptyset`$ receive no additional terms, so the induction over the modes of $`𝒩`$ closes. As $`\prod P_i\le1/(1-\sum b_i^s)\le\frac43`$, we have for every $`\kappa`$

```math
\sup_\iota\sum_e\widetilde N^e_\iota\le\tfrac43L^s\sup_\iota\sum_eN^e_\iota+\tfrac43e^{2s}\sum_{i\in𝒩}N^{\{1\}}_{(i,i)}\le\Bigl(\tfrac43L^s+\tfrac43e^{2s}\,\#𝒩\Bigr)\sup_\iota\sum_eN^e_\iota .
```

Summation over $`\kappa`$ gives the assertion. ∎

The critical point is the last inequality. The pairs $`(i,i)`$ do not depend on $`𝔪`$, so the supremum over $`\iota`$ may be taken after the sum over $`𝔪`$, as (4.3) requires. The sum over $`i\in𝒩`$ then costs $`\#𝒩`$ and nothing else. The flat statement for $`𝒩=\emptyset`$ is Step B with weights that do not depend on the support.

## 6. Second derivation of Lemma 5.5

*Reduction to exponents.* For one ordered tuple $`\lambda=(𝔫_1,\dots,𝔫_r)`$ the sum of the $`s`$-th powers of the new coefficients, multiplied by $`e^{s|𝔪|}`$, is at most $`(|\widetilde P'(\lambda)|\prod\alpha(𝔫_i))^s`$. At most six letters are used for the estimate. Their choice costs $`r^6\cdot CY^6`$ (for spectators $`\sum(\langle i\rangle/Y)^{-qs/4}\le CY`$), and every other letter gives a factor $`A^{1/50}`$ by (5.11). So the sum over all tuples costs at most $`2^{10^{-5}x}`$, and it is enough to find the largest exponent of one term. Write all sizes as $`2^{(\dots)x}`$, with $`x=m_n`$ in (a), (b) and $`x=m_l`$ in (c), and $`\langle j\rangle=Y^t`$, so $`\langle j\rangle^q=2^{3tx}`$. The exponent of $`u_n`$ is $`U(t)=\max(-1.2-3t,-2.4)`$.

*(a), (b).* The amplitudes have the exponents $`\frac12U(t)\in[-1.2,-0.6]`$ (far), at most $`-1.2`$ (spectators), and at most $`-a`$ with $`a=0.495\,x^-/x`$ (close modes in $`\mathrm{supp}\,k`$; in (a) all close modes). Let $`h`$ be the mode of $`𝔪`$ with the smallest unit.

* *$`h\in\,\mathrm{supp}\,k`$ is close.* The reciprocal unit has the exponent at most $`1.2+2g+2\cdot10^{-7}=1.2002002`$, and there are at least six letters: total $`-6a+1.2002002`$.
* *$`h\in\,\mathrm{supp}\,k`$ is far, at the height $`t`$.* If $`|k_h|\ge2`$, two letters cancel the unit and at least four remain: $`-4a`$. If $`|k_h|=1`$, there is a partner $`j'\in\,\mathrm{supp}\,k`$ with $`t'\ge t`$ up to a power of $`r`$. If $`j'`$ is far, the two letters cancel the unit: $`-4a`$. If $`j'`$ is close, then $`t\le10^{-7}`$ up to a power of $`r`$, so the reciprocal unit has the exponent at most $`1.2002`$, and the total is again at most $`-6a+1.2002002`$.
* *$`h\notin\,\mathrm{supp}\,k`$.* The coefficient contains the factor $`𝔲_h`$, which cancels the unit: $`-4a`$.
* *$`e\ne\emptyset`$.* The letters of $`\mathrm{supp}\,k`$ remain: $`-4a`$.

So the maximum is $`-6a+1.2002002`$; it belongs to six inactive close letters. In exact fractions it is $`-\frac{8848999}{5000000}=-1.7697998`$ in (a), and with $`x^-\ge0.999x-1`$ it is $`-\frac{8834149}{5000000}=-1.7668298`$ in (b). Multiplied by $`s`$ these are $`-0.17698`$ and $`-0.17668`$, below $`-0.1769`$ and $`-0.1765`$ with room for $`2^{10^{-5}x}`$.

*(c).* Two letters of $`\mathrm{supp}\,k`$ give $`-1.2`$ each: the first one has $`t\ge0.999`$, and if the second one is lower than $`Y_l^{0.4}`$, then $`r\ge Y_l^{1/2}`$, and a power of $`r`$ pays for it. For $`e\ne\emptyset`$ this is $`-2.4`$, hence $`-0.24`$ after multiplication by $`s`$. For $`e=\emptyset`$ let $`w_4=Y_l^{t_4}`$. There are two more letters of height $`\ge t_4`$, and (3.7) gives the additional exponent $`\min(0,12t_4-5.994)`$. The total is

* $`t_4\ge\frac12`$: at most $`-2.4-2.4=-4.8`$;
* $`0.4\le t_4<\frac12`$: $`-4.8+\min(0,12t_4-5.994)\le-4.8`$;
* $`\frac14\le t_4<0.4`$: $`-2.4-1.2-3t_4+12t_4-5.994<-5.99`$;
* $`t_4<\frac14`$: at most $`-2.4+3-5.994=-5.394`$.

The maximum is $`-4.8`$. Divided by the flat weight $`2^{-2.4x}`$ and multiplied by $`s`$ this is again $`-0.24`$, below $`-0.239`$. ∎

`lemma55_second.py` finds the same maxima by enumerating all vertices of the piecewise linear problem, without the case distinction of the text.

## 7. Computer checks

**Exact arithmetic**, no failure:

* `check_numbers.py`, `check_sec13_part.py`, `check_55.py` ((5.5), also for small $`m_0`$), `lemma55_second.py`, and a comparison of v0 with v1 by a program which needs unpublished files and is not published for this reason;
* `check_lemma52_53.py`: the hypotheses (4.9) and (ii) of Lemma 4.6 for Lemmas 5.2 and 5.3 with the true $`q,M,g,\mu`$, 456 cases at all break points;
* `brute_struct.py`: (4.2) in 921600 cases, (5.10) in 25300, (5.9) in 19921, (4.10) for 153187 monomials.

**Floating point, random examples.** This is not proof; I used it only to try to break the statements. The number is the largest quotient of the left side and the claimed bound.

| Statement | Largest quotient | Limits of the test |
|---|---|---|
| Lemma 4.1 (value; difference) | 0.498; 0.006 | 3 dynamic modes, second order in $`w`$ |
| Lemmas 4.2, 4.3 ($`w`$; difference) | 0.039; $`10^{-4}`$ | up to 12 modes, up to $`t^3`$; the series agrees with Runge–Kutta up to $`3\cdot10^{-10}`$ |
| Lemma 4.4(b): $`(𝔲^+)^s[\![g']\!]`$ against $`\frac12`$, if the hypothesis with $`C=2(2e^{2s}+6)`$ is almost an equality | 0.522 | 2966 systems, up to 6 dynamic modes |
| Lemma 4.5 with $`(1+\#𝒩)L^s`$; flat statement | 1.000; 0.922 | up to 25 new modes, degree $`\le6`$ |
| Section 5 above: Step B; Step A; result | 1.000; 0.979; 0.728 | up to 5 new modes |
| Lemma 4.6(a); (b) with $`C_L^s`$ only | 0.990; 0.984 | up to 30 modes |
| Lemma 5.5, exponents for integer modes, $`q=10`$ to $`100`$ | never exceeded; attained in (b) up to $`5\cdot10^{-5}x`$ | 2.4 million random cases and all break points; $`q`$ is not the true one |

## 8. Outside my part

I re-derived the places where Sections 4 and 5 are used, and found no error there: 6.2–6.5 (Lemmas 6.2 and 6.3, (6.8)–(6.15), the table for $`\Delta`$, (6.2)), Section 7 as far as the systems enter, 8.1–8.3 with all exponents, and the modifications of Section 5 in 13.3. In particular all hypotheses of my lemmas are satisfied where they are quoted:

* Lemma 4.4(b) in Lemma 6.3(b);
* Lemma 4.3(b) for $`V^{(l)}`$ in 6.4;
* Lemma 5.3 together with Lemma 4.3(a) in 6.5;
* the proof of Lemma 4.5 in Lemma 8.1;
* the estimate of $`J^{(n+1)}-J^{(n)}`$ that Lemmas 5.1 and 5.2(b) need, which is (6.1);
* $`C_L=2^{(2g+3\epsilon)m_n}`$ in 13.3.

Not checked by me: the proofs in Sections 2 and 3 (read, not re-derived); the probabilistic and measure-theoretic parts of Sections 9, 10 and 13 beyond the uses above; Sections 0, 1, 11, 12. My verdict on Sections 4 and 5 is conditional on (3.7) and Lemma 3.2.

## 9. Comparison with the other reports

Sections 1–8 were written and saved at 00:08 UTC on 31 December, before I looked at any other report. Afterwards I changed only wording, notation, one line number, and the reason for $`s_i\le\frac12p_{n,i}`$ in 4(g). Then I searched the reports of auditors 1, 3, 4, 5 and 6 for remarks on Sections 4 and 5. None of them reports an error there, and my verdict did not change.

* Finding 8 agrees with a remark of auditor 3 on the domains of $`𝔖_n`$ and $`𝔖_{n+1}`$.
* Auditor 5 (finding 5) says that (5.8) needs, for spectators, the estimate from the proof of (5.5). This is not necessary. A spectator $`i\in S_n`$ is not in $`\Lambda_n^{\rm c}`$, so $`J_i^{(n)}\le2.1\cdot2^{-(1.2+g)m_n}\langle i\rangle^{-q}\le\frac12p_{n,i}`$. The reason given in the text, "by definition of $`\Lambda_n^{\rm c}`$", is therefore sufficient, also in Section 13.3.
